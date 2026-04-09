import os
import zipfile
import shutil
import json
import asyncio
from app.utils.helpers import get_env
from huggingface_hub import AsyncInferenceClient

HF_TOKEN = get_env("HUGGINGFACE_API_TOKEN")
MODEL = "meta-llama/Llama-3.1-8B-Instruct"

client = AsyncInferenceClient(token=HF_TOKEN)

async def apply_fixes_and_zip(zip_path: str, report_data: list, session_id: str) -> str:
    """
    Extracts the zip, applies AI fixes for EACH file mentioned in the report,
    and returns a path to a NEW zipped project.
    """
    extract_path = f"uploads/{session_id}_fix_extracted"
    os.makedirs(extract_path, exist_ok=True)
    
    # 1. Extract original
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
        
    # 2. Iterate through files in report
    for file_report in report_data:
        file_rel_path = file_report["file"]
        issues = file_report["issues"]
        
        full_path = os.path.join(extract_path, file_rel_path)
        if not os.path.exists(full_path):
            continue
            
        with open(full_path, "r", encoding="utf-8") as f:
            original_code = f.read()
            
        # Call AI to fix ALL issues in this file at once
        fixed_code = await _fix_file_with_ai(original_code, issues)
        
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(fixed_code)
            
    # 3. Re-zip
    out_zip = f"uploads/{session_id}_fixed.zip"
    shutil.make_archive(out_zip.replace(".zip", ""), 'zip', extract_path)
    
    # Cleanup extracted folder
    shutil.rmtree(extract_path, ignore_errors=True)
    
    return out_zip

async def _fix_file_with_ai(code: str, issues: list) -> str:
    """Request a full file fix from the LLM based on detected issues."""
    issues_desc = "\n".join([f"- Line {i['line']}: {i['message']} (Fix logic: {i.get('fix')})" for i in issues])
    
    prompt = f"""
You are an expert React developer. I have a file with the following issues:
{issues_desc}

Here is the original code:
```javascript
{code}
```

Please provide the FULL corrected code for this file. 
Return ONLY the code, no explanation, no markdown blocks.
Ensure you fix all mentioned issues while preserving the rest of the logic.
"""

    try:
        response = await client.text_generation(
            prompt,
            model=MODEL,
            max_new_tokens=2048,
            temperature=0.1
        )
        return response.strip().replace("```javascript", "").replace("```", "")
    except Exception:
        return code # Fallback to original on error

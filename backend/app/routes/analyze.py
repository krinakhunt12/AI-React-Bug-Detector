import os
import uuid
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import StreamingResponse
import json
from app.services.file_service import save_upload, extract_zip, get_react_files, cleanup
from app.services.detector import run_all_detectors
from app.services.fix_service import apply_fixes_and_zip
from app.models.schema import ReportResponse, FileReport, Issue

router = APIRouter()


@router.post("/analyze", response_model=ReportResponse)
async def analyze(
    file: UploadFile = File(...),
):
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only .zip files are accepted")

    session_id = str(uuid.uuid4())
    upload_path = f"uploads/{session_id}"
    extract_path = f"uploads/{session_id}_extracted"

    try:
        # Step 1: Save and extract uploaded ZIP
        zip_path = await save_upload(file, upload_path)
        extract_zip(zip_path, extract_path)

        # Step 2: Collect all React-relevant files
        react_files = get_react_files(extract_path)
        if not react_files:
            raise HTTPException(status_code=422, detail="No .js/.jsx/.ts/.tsx files found in ZIP")

        # Step 3: Analyze each file
        report_data = []
        for file_info in react_files:
            rel_path = file_info["path"]
            content = file_info["source"]
            
            # Run the new consolidated detectors
            raw_issues = run_all_detectors(content)
            
            if raw_issues:
                # Map raw dicts to Issue models
                issues = [Issue(**i) for i in raw_issues]
                report_data.append(FileReport(file=rel_path, issues=issues))

        return ReportResponse(status="success", report=report_data)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    finally:
        cleanup(upload_path)
        cleanup(extract_path)


@router.post("/fix")
async def fix_project(
    file: UploadFile = File(...),
    report_json: str = Form(...),
):
    """Apply fixes based on the report and return a fixed ZIP."""
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only .zip files are accepted")

    session_id = str(uuid.uuid4())
    upload_path = f"uploads/{session_id}"

    try:
        # Load the report
        try:
            report_data = json.loads(report_json)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid report JSON")

        # Save uploaded ZIP
        zip_path = await save_upload(file, upload_path)

        # Run fix process
        fixed_zip_path = await apply_fixes_and_zip(zip_path, report_data, session_id)

        # Stream it back
        def iterfile():
            with open(fixed_zip_path, mode="rb") as stream:
                yield from stream
            cleanup(fixed_zip_path)

        return StreamingResponse(
            iterfile(),
            media_type="application/zip",
            headers={"Content-Disposition": f"attachment; filename=fixed_project.zip"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fix failed: {str(e)}")

    finally:
        cleanup(upload_path)

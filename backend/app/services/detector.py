from app.detectors.state.state_mutation import detect_state_mutation
from app.detectors.jsx.inline_function_jsx import detect_inline_function_jsx
from app.detectors.performance.missing_usememo import detect_missing_usememo
from app.detectors.hooks.missing_usecallback import detect_missing_usecallback
from app.detectors.api.api_in_render import detect_api_in_render
from app.detectors.structure.large_component import detect_large_component
from app.detectors.structure.prop_drilling import detect_prop_drilling
from app.detectors.jsx.missing_key_advanced import detect_missing_key_advanced
from app.detectors.state.uncontrolled_input import detect_uncontrolled_input
from app.detectors.performance.console_log import detect_console_log


def run_all_detectors(code: str):
    issues = []

    detectors = [
        detect_state_mutation,
        detect_inline_function_jsx,
        detect_missing_usememo,
        detect_missing_usecallback,
        detect_api_in_render,
        detect_large_component,
        detect_prop_drilling,
        detect_missing_key_advanced,
        detect_uncontrolled_input,
        detect_console_log
    ]

    for detector in detectors:
        issues.extend(detector(code))

    return issues
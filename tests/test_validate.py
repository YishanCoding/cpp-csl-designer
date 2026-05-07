import pytest
from scripts.validate import validate_design_md, validate_plan_json, ValidationError

VALID_DESIGN = {
    "app_name": "JuJuBit", "platform": "appstore",
    "design_direction": "毕业季", "primary_color": "#FF5A11", "scene": "2A",
}

VALID_CPP_PLAN = {
    "strategy": "2+1",
    "panorama": {"slot": [1,2], "width": 2580, "height": 2796,
                 "headline": "Graduate in Style", "scene": "2A", "gpt_prompt": "prompt"},
    "feature_screen": {"slot": 3, "type": "feature_grid",
                       "headline": "AI Does Work", "gpt_prompt": "prompt"},
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(4, 11)],
    "copy": {"promotional_text": "Graduation season is here.", "cpp_name": "JuJuBit - Grad"}
}

VALID_CSL_PLAN = {
    "strategy": "2+2",
    "feature_graphic": {"size": "1024x500", "headline": "Design Anything",
                        "scene": "2A", "gpt_prompt": "prompt"},
    "panorama": {"slot": [1,2], "width": 2160, "height": 1920,
                 "headline": "Create What You Love", "gpt_prompt": "prompt"},
    "feature_screens": [
        {"slot": 3, "type": "feature", "headline": "AI Magic", "gpt_prompt": "prompt"},
        {"slot": 4, "type": "benefit_cta", "headline": "Ship It Fast", "gpt_prompt": "prompt"},
    ],
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(5, 9)],
    "copy": {"short_description": "AI custom collectibles. Describe it, we build it.",
             "full_description": "JuJuBit turns your ideas into collectibles."}
}

def test_valid_design_md_passes():
    validate_design_md(VALID_DESIGN)

def test_design_md_missing_required_raises():
    bad = {k: v for k, v in VALID_DESIGN.items() if k != "scene"}
    with pytest.raises(ValidationError):
        validate_design_md(bad)

def test_design_md_bad_color_raises():
    bad = {**VALID_DESIGN, "primary_color": "orange"}
    with pytest.raises(ValidationError):
        validate_design_md(bad)

def test_valid_cpp_plan_passes():
    validate_plan_json(VALID_CPP_PLAN, "appstore")

def test_valid_csl_plan_passes():
    validate_plan_json(VALID_CSL_PLAN, "googleplay")

def test_cpp_promotional_text_too_long_raises():
    bad = {**VALID_CPP_PLAN, "copy": {"promotional_text": "x" * 171, "cpp_name": "JuJuBit"}}
    with pytest.raises(ValidationError, match="promotional_text"):
        validate_plan_json(bad, "appstore")

def test_csl_short_description_too_long_raises():
    bad = {**VALID_CSL_PLAN, "copy": {**VALID_CSL_PLAN["copy"], "short_description": "x" * 81}}
    with pytest.raises(ValidationError, match="short_description"):
        validate_plan_json(bad, "googleplay")

import pytest
from scripts.build_prompts import build_prompts_md

DESIGN_CPP = {"app_name": "JuJuBit", "platform": "appstore", "design_direction": "毕业季",
               "primary_color": "#FF5A11", "accent_color": "#000000", "scene": "2A", "tone": "energetic",
               "target_audience": "Gen Z students"}
DESIGN_CSL = {**DESIGN_CPP, "platform": "googleplay"}

CPP_PLAN = {
    "strategy": "2+1",
    "panorama": {"slot": [1,2], "width": 2580, "height": 2796, "headline": "Graduate in Style",
                 "scene": "2A", "gpt_prompt": "Wide graduation panoramic scene"},
    "feature_screen": {"slot": 3, "type": "feature_grid", "headline": "AI Does The Work",
                       "gpt_prompt": "Feature grid screen"},
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(4, 11)],
    "copy": {"promotional_text": "Graduation season. Design yours.", "cpp_name": "JuJuBit - Grad Season"}
}

CSL_PLAN = {
    "strategy": "2+2",
    "feature_graphic": {"size": "1024x500", "headline": "Design Anything", "scene": "2A", "gpt_prompt": "Wide hero"},
    "panorama": {"slot": [1,2], "width": 2160, "height": 1920, "headline": "Create What You Love", "gpt_prompt": "Panoramic"},
    "feature_screens": [
        {"slot": 3, "type": "feature", "headline": "AI Magic", "gpt_prompt": "Feature screen"},
        {"slot": 4, "type": "benefit_cta", "headline": "Ship It Fast", "gpt_prompt": "CTA screen"},
    ],
    "default_overlays": [{"slot": i, "headline": f"Feature {i}"} for i in range(5, 9)],
    "copy": {"short_description": "AI custom collectibles. Describe it, we build it.",
             "full_description": "JuJuBit turns ideas into collectibles."}
}

def test_cpp_panorama_section():
    md = build_prompts_md(DESIGN_CPP, CPP_PLAN)
    assert "Screen 01-02" in md and "2580" in md and "Graduate in Style" in md

def test_cpp_crop_instruction():
    md = build_prompts_md(DESIGN_CPP, CPP_PLAN)
    assert "x=1290" in md

def test_cpp_feature_screen():
    md = build_prompts_md(DESIGN_CPP, CPP_PLAN)
    assert "Screen 03" in md and "AI Does The Work" in md

def test_cpp_copy():
    md = build_prompts_md(DESIGN_CPP, CPP_PLAN)
    assert "Promotional Text" in md and "Graduation season" in md

def test_csl_feature_graphic():
    md = build_prompts_md(DESIGN_CSL, CSL_PLAN)
    assert "Feature Graphic" in md and "1024" in md and "500" in md

def test_csl_panorama_with_crop():
    md = build_prompts_md(DESIGN_CSL, CSL_PLAN)
    assert "Screen 01-02" in md and "2160" in md and "x=1080" in md

def test_csl_both_feature_screens():
    md = build_prompts_md(DESIGN_CSL, CSL_PLAN)
    assert "Screen 03" in md and "Screen 04" in md

def test_csl_copy():
    md = build_prompts_md(DESIGN_CSL, CSL_PLAN)
    assert "Short Description" in md and "AI custom collectibles" in md

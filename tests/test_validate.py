import pytest
from scripts.validate import (
    ValidationError,
    validate_design_md,
    validate_landscape_status,
    validate_plan_json,
)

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

def test_valid_landscape_status_passes():
    validate_landscape_status({
        "schema_version": 1,
        "version": "v007",
        "generation_backend": "codex-direct",
        "ui_source_path": "assets/app-ui/ios/default-home.png",
        "visual_status": "visual_pass",
        "export_status": "export_pass",
        "top_level_copied": True,
        "final_size": "2688x1242",
        "promo_text": "From idea to custom miniature.",
        "promo_text_chars": 30,
        "ocr_text_gate": {
            "required": True,
            "status": "manual_review",
            "expected_headline": "WHAT IF YOUR IDEA BECAME REAL?",
            "notes": "Manual visual check recorded."
        },
        "physical_printability_gate": {
            "status": "pass",
            "no_floating_parts": True,
            "no_transparent_product_parts": True,
            "notes": "Printable miniature check passed."
        },
        "card_geometry_gate": {
            "status": "pass",
            "card_height_matches_reference": True,
            "lower_edge_or_next_card_visible": True,
            "hero_large_enough": True,
            "top_overflow_only": True,
            "left_right_contained": True,
            "notes": "First card geometry matches JuJuBit reference."
        },
        "subject_consistency_gate": {
            "status": "pass",
            "outer_scene_primary_subject": "central black knight",
            "phone_card_subject": "central black knight",
            "subject_reproduction_contract": "right hand holds sword handle, left forearm carries shield, same helmet and base",
            "matches_outer_subject": True,
            "no_added_head_or_silhouette_decorations": True,
            "hand_pose_matches_outer_subject": True,
            "left_right_hand_roles_match": True,
            "visible_hand_anatomy_matches": True,
            "weapon_grip_matches_outer_subject": True,
            "weapon_contact_point_matches": True,
            "no_hidden_or_simplified_hands": True,
            "local_crop_review_done": True,
            "notes": "Same subject."
        },
        "phone_scene_integration_gate": {
            "status": "pass",
            "screen_color_matches_environment": True,
            "phone_lighting_matches_environment": True,
            "reflections_present": True,
            "notes": "Phone integrated into scene."
        },
        "reject_reasons": []
    })

def test_landscape_status_blocks_long_promo_text():
    bad = {
        "schema_version": 1,
        "version": "v007",
        "generation_backend": "codex-direct",
        "ui_source_path": "assets/app-ui/ios/default-home.png",
        "visual_status": "draft",
        "export_status": "not_exported",
        "top_level_copied": False,
        "promo_text": "x" * 171,
        "promo_text_chars": 171,
        "reject_reasons": []
    }
    with pytest.raises(ValidationError, match="promo_text"):
        validate_landscape_status(bad)

def test_landscape_status_blocks_top_level_without_visual_pass():
    bad = {
        "schema_version": 1,
        "version": "v007",
        "generation_backend": "codex-direct",
        "ui_source_path": "assets/app-ui/ios/default-home.png",
        "visual_status": "draft",
        "export_status": "export_pass",
        "top_level_copied": True,
        "final_size": "2688x1242",
        "promo_text": "From idea to custom miniature.",
        "promo_text_chars": 30,
        "ocr_text_gate": {"required": True, "status": "manual_review"},
        "physical_printability_gate": {"status": "pass"},
        "card_geometry_gate": {"status": "pass"},
        "subject_consistency_gate": {"status": "pass"},
        "phone_scene_integration_gate": {"status": "pass"},
        "reject_reasons": []
    }
    with pytest.raises(ValidationError, match="visual_status"):
        validate_landscape_status(bad)

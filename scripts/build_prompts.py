from datetime import datetime
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

TEMPLATES = Path(__file__).parent.parent / "templates"

def build_prompts_md(design_meta: dict, plan: dict) -> str:
    platform = design_meta["platform"]
    template_name = "prompts_cpp.md.j2" if platform == "appstore" else "prompts_csl.md.j2"
    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=select_autoescape(),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template(template_name)
    return template.render(
        design=design_meta,
        plan=plan,
        now_str=datetime.now().strftime("%Y-%m-%d %H:%M"),
    )


if __name__ == "__main__":
    import argparse, json, sys
    import frontmatter
    from scripts.validate import validate_design_md, validate_plan_json

    p = argparse.ArgumentParser()
    p.add_argument("--design-md", required=True)
    p.add_argument("--plan-json", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    design = frontmatter.load(args.design_md)
    plan = json.loads(Path(args.plan_json).read_text())
    validate_design_md(design.metadata)
    validate_plan_json(plan, design.metadata["platform"])
    md = build_prompts_md(design.metadata, plan)
    Path(args.out).write_text(md)
    print(f"✓ prompts.md → {args.out}", file=sys.stderr)

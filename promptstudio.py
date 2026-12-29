#!/usr/bin/env python3
"""AI Prompt Studio — by Abu Talha / Cyber Solution BD. Build professional AI prompts from a simple idea."""
def build(idea,role="expert assistant",tone="clear and professional"):
    return (f"You are a {role}. Task: {idea}\nTone: {tone}.\n"
            "Give step-by-step output, examples, and a short summary. Ask if anything is unclear.")
def main():
    import argparse,json;a=argparse.ArgumentParser();a.add_argument("idea",nargs="+");a.add_argument("--role",default="expert assistant");a.add_argument("--tone",default="clear and professional");x=a.parse_args()
    print(build(" ".join(x.idea),x.role,x.tone))

if __name__=="__main__":main()

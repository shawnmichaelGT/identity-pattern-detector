#!/usr/bin/env python3
"""Command-line interface for the Identity Pattern Detector."""

import argparse
import asyncio
import sys
from pathlib import Path

from core.models import DetectionRequest
from core.detector import IdentityPatternDetector
from core.patterns import IDENTITY_PATTERNS

SAMPLE_REFLECTIONS = {
    "shrinking": "Honestly, the client praised the presentation, but I think I just got lucky. It wasn't really a big deal. Anyone could have put those slides together if they had the data.",
    "proving": "I had to stay up until 2am rewriting every single slide because they need to see that I'm fully on top of this. If I don't do it perfectly, they'll think I can't handle the VP role. I can't afford to look weak in front of the board.",
    "over_functioning": "I had to step in and fix the team's project plan over the weekend. It's just faster if I do it myself. Nobody else was handling it, and I couldn't just let them fail even though it's exhausting me.",
    "avoiding": "We probably need more data before having that tough conversation with Sarah about her output. It's just not the right timing with end-of-quarter coming up, so I'm putting it on the backburner for now.",
    "defending": "In my defense, that mistake wasn't my fault. They don't understand the context or how tight the deadline was. If you look at the circumstances, I made the only logical call.",
    "owning": "I take full responsibility for the missed deadline. I chose to prioritize the architecture review over the UI polish, and moving forward I will communicate that trade-off much earlier to stakeholders."
}


async def main():
    parser = argparse.ArgumentParser(
        description="Detect unconscious identity patterns and linguistic tethers in client reflections."
    )
    parser.add_argument("text", nargs="?", help="Text string to analyze")
    parser.add_argument("-f", "--file", help="Path to text or markdown file to analyze")
    parser.add_argument(
        "-s", "--sample",
        choices=list(SAMPLE_REFLECTIONS.keys()),
        help="Run against a preset sample pattern (e.g. shrinking, proving, over_functioning)"
    )
    parser.add_argument("--context", help="Optional context note (e.g. 'post-board reflection')")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of formatted text")

    args = parser.parse_args()

    content = ""
    if args.sample:
        content = SAMPLE_REFLECTIONS[args.sample]
        print(f"\n[Running against sample '{args.sample}']:\n\"{content}\"\n")
    elif args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f"Error: File {args.file} not found.", file=sys.stderr)
            sys.exit(1)
        content = file_path.read_text(encoding="utf-8")
    elif args.text:
        content = args.text
    else:
        parser.print_help()
        print("\nTip: Try running: python cli.py --sample shrinking")
        sys.exit(0)

    detector = IdentityPatternDetector()
    req = DetectionRequest(text=content, context=args.context)
    resp = await detector.detect(req)

    if args.json:
        print(resp.model_dump_json(indent=2))
        return

    # Formatted terminal output
    try:
        from rich.console import Console
        from rich.panel import Panel
        from rich.table import Table

        console = Console()
        console.print()
        console.rule("[bold cyan]IDENTITY PATTERN DETECTION REPORT[/bold cyan]")
        console.print(f"[bold]Analyzer Mode:[/bold] {resp.model_used}")
        console.print(f"[bold]Primary Pattern:[/bold] [yellow]{resp.primary_pattern}[/yellow]")
        console.print(f"[bold]Identity Friction Level:[/bold] [magenta]{resp.friction_level}[/magenta]")
        console.print(f"[italic]{resp.executive_summary}[/italic]\n")

        if not resp.patterns:
            console.print("[green]No acute identity patterns detected. Presence appears grounded.[/green]\n")
            return

        table = Table(title="Detected Identity Patterns", show_header=True, header_style="bold magenta")
        table.add_column("Pattern", style="cyan", width=18)
        table.add_column("Category", style="dim", width=16)
        table.add_column("Conf.", justify="right", width=8)
        table.add_column("Linguistic Evidence / Quotes", width=42)

        for pat in resp.patterns:
            quotes = "\n".join([f"• \"{ev.quote}\" ({ev.marker})" for ev in pat.evidence]) if pat.evidence else "Syntactic inference"
            table.add_row(
                pat.pattern_name,
                pat.category,
                f"{int(pat.confidence * 100)}%",
                quotes
            )

        console.print(table)
        console.print()

        top = resp.patterns[0]
        if top.coaching_inquiry:
            inquiry_panel = Panel(
                f"[bold yellow]\"{top.coaching_inquiry}\"[/bold yellow]",
                title=f"[bold]Recommended Socratic Inquiry for {top.pattern_name}[/bold]",
                border_style="yellow"
            )
            console.print(inquiry_panel)
            console.print()

    except ImportError:
        # Fallback if rich is not installed
        print("=" * 60)
        print("IDENTITY PATTERN DETECTION REPORT")
        print("=" * 60)
        print(f"Analyzer Mode:    {resp.model_used}")
        print(f"Primary Pattern:  {resp.primary_pattern}")
        print(f"Friction Level:   {resp.friction_level}")
        print(f"Summary:          {resp.executive_summary}\n")

        for pat in resp.patterns:
            print(f"--- {pat.pattern_name} ({pat.category}) - Confidence: {int(pat.confidence * 100)}% ---")
            for ev in pat.evidence:
                print(f"  * Quote: \"{ev.quote}\" [Marker: {ev.marker}]")
            print(f"  * Socratic Inquiry: \"{pat.coaching_inquiry}\"\n")


if __name__ == "__main__":
    asyncio.run(main())

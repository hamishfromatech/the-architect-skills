# The Architect Skills

A modular skill-based system for business productivity and automation.

**Maintained and managed by [The A-Tech Corporation PTY LTD](https://theatechcorporation.com)**

## Overview

The Architect is a collection of specialized skills designed to assist with everyday business tasks. Each skill is self-contained with its own documentation, Python scripts, and examples.

## Claude Code Plugin

This repository is a Claude Code project plugin. Claude Code automatically discovers the `skills/` directory and loads each skill's `SKILL.md`, so the existing trigger phrases work out of the box.

### Plugin slash commands

| Command | Purpose |
|---------|---------|
| `/architect` | List all skills or show details for a specific skill |
| `/architect-validate` | Validate all skills or a specific skill |
| `/architect-create-skill` | Scaffold a new skill using the built-in generator |

### How it works

- `.claude-plugin/plugin.json` declares the plugin metadata and command directory.
- `commands/*.md` define the slash commands that Claude Code registers.
- The existing `skills/*/` directories are auto-discovered by Claude Code's skill loader.

### Using skills naturally

You do not need to use slash commands for every skill. Just ask Claude Code naturally using the trigger phrases in each `SKILL.md`, for example:

- "create an invoice"
- "merge these PDFs"
- "read this spreadsheet and summarize it"
- "create a project plan"

## Skills

### Core Business Skills

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [Email Composer](skills/email-composer/SKILL.md) | Professional email composition | Tone analysis, templates, formatting |
| [Document Generator](skills/document-generator/SKILL.md) | Business document creation | Proposals, contracts, memos, letters |
| [Meeting Summarizer](skills/meeting-summarizer/SKILL.md) | Meeting notes processing | Action item extraction, formatting |
| [Task Prioritizer](skills/task-prioritizer/SKILL.md) | Task organization | Eisenhower matrix, MoSCoW, weighted scoring |
| [Report Writer](skills/report-writer/SKILL.md) | Business report generation | Status reports, progress reports, executive summaries |

### Content Creation Skills

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [PowerPoint Generator](skills/powerpoint-generator/SKILL.md) | Presentation creation | Slides, charts, tables, images |
| [Video Creator](skills/video-creator/SKILL.md) | Video production | Clips, overlays, audio, transitions |

### Business Operations Skills

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [Invoice Generator](skills/invoice-generator/SKILL.md) | Billing documents | Invoices, quotes, estimates, payment terms |
| [CRM Assistant](skills/crm-assistant/SKILL.md) | Relationship management | Contact summaries, follow-ups, status tracking |
| [Project Planner](skills/project-planner/SKILL.md) | Project planning | Timelines, milestones, WBS, dependencies |
| [Budget Estimator](skills/budget-estimator/SKILL.md) | Financial planning | Budgets, cost estimates, ROI calculations |
| [Risk Assessor](skills/risk-assessor/SKILL.md) | Risk management | Risk registers, scoring, mitigation plans |

### Document & Spreadsheet Skills

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [Spreadsheet Assistant](skills/spreadsheet-assistant/SKILL.md) | Excel/CSV handling | Read, write, convert, summarize |
| [Document Formatter](skills/document-formatter/SKILL.md) | Word documents | Create and format .docx files |
| [PDF Toolkit](skills/pdf-toolkit/SKILL.md) | PDF operations | Merge, split, extract text, create |
| [Data Cleaner](skills/data-cleaner/SKILL.md) | Data preparation | Trim, deduplicate, remap, normalize |

### Meta Skill

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [Create Skill](skills/create-skill/SKILL.md) | Self-evolution capability | Generate, validate, and template new skills |

## Quick Start

Each skill follows a consistent structure:

```
skills/
└── skill-name/
    ├── SKILL.md           # Skill definition and triggers
    ├── scripts/           # Python utilities
    │   └── module.py
    ├── references/        # Documentation and guides
    │   └── guide.md
    └── examples/          # Usage examples
        └── examples.md
```

### Using Skills

Skills are triggered by specific phrases. For example:

- **Email Composer**: "write an email", "compose an email", "draft an email"
- **Document Generator**: "create a proposal", "write a contract", "generate a memo"
- **Meeting Summarizer**: "summarize the meeting", "create meeting notes", "extract action items"
- **Task Prioritizer**: "prioritize my tasks", "organize my work", "rank priorities"
- **Report Writer**: "write a report", "create a status report", "generate an executive summary"
- **PowerPoint Generator**: "create a PowerPoint", "make a presentation", "generate slides"
- **Video Creator**: "create a video", "make a video", "edit video", "combine videos"
- **Invoice Generator**: "create an invoice", "generate a quote", "make an estimate"
- **CRM Assistant**: "summarize a contact", "CRM update", "write a follow-up email"
- **Project Planner**: "create a project plan", "build a timeline", "define milestones"
- **Budget Estimator**: "create a budget", "estimate costs", "calculate ROI"
- **Risk Assessor**: "assess risks", "create a risk register", "risk mitigation plan"
- **Spreadsheet Assistant**: "read a spreadsheet", "create a spreadsheet", "convert CSV to Excel"
- **Document Formatter**: "create a Word document", "format a Word document", "create a DOCX"
- **PDF Toolkit**: "merge PDFs", "split a PDF", "extract text from PDF", "create a PDF"
- **Data Cleaner**: "clean data", "remove duplicates", "standardize CSV data", "prepare data for import"

### Creating New Skills

Use the `create-skill` skill to extend The Architect:

```python
from skills.create_skill.scripts.skill_generator import SkillGenerator, SkillConfig, SkillType

generator = SkillGenerator()

config = SkillConfig(
    name="my-new-skill",
    description="Description of what this skill does",
    trigger_phrases=[
        "trigger phrase 1",
        "trigger phrase 2",
        "trigger phrase 3",
    ],
    skill_type=SkillType.UTILITY,
)

result = generator.create_skill(config)
print(f"Created: {result.path}")
```

## Skill Details

### Email Composer

Composes professional emails with appropriate tone and structure.

**Capabilities:**
- Formal, semi-formal, and casual tone support
- Email template management
- Structure validation
- Tone analysis

**Python Modules:**
- `email_formatter.py` - Format and validate email structure
- `template_manager.py` - Manage email templates
- `tone_analyzer.py` - Analyze email tone

---

### Document Generator

Generates business documents from templates.

**Capabilities:**
- Proposals, contracts, reports
- Memos, letters, agreements
- Markdown and HTML output
- Custom templates

**Python Modules:**
- `document_builder.py` - Build documents from templates

---

### Meeting Summarizer

Transforms raw meeting notes into structured summaries.

**Capabilities:**
- Parse unstructured notes
- Extract action items
- Identify decisions
- Format summaries

**Python Modules:**
- `meeting_parser.py` - Parse and structure meeting notes

---

### Task Prioritizer

Organizes and prioritizes tasks using proven methodologies.

**Capabilities:**
- Eisenhower Matrix
- MoSCoW prioritization
- Weighted scoring
- Daily planning

**Python Modules:**
- `priority_scorer.py` - Calculate priority scores

---

### Report Writer

Creates professional business reports.

**Capabilities:**
- Status reports
- Progress reports
- Executive summaries
- Analysis reports

**Python Modules:**
- `report_generator.py` - Generate reports from templates

---

### PowerPoint Generator

Creates professional PowerPoint presentations programmatically.

**Capabilities:**
- Create presentations from scratch
- Add slides with various layouts
- Insert images, tables, and charts
- Format text and shapes
- Export to .pptx format

**Python Modules:**
- `presentation_builder.py` - Build presentations from structured data

---

### Video Creator

Produces videos using MoviePy and FFmpeg.

**Capabilities:**
- Create videos from images
- Concatenate video clips
- Add text overlays and titles
- Mix audio tracks
- Apply transitions and effects
- Export to MP4, GIF, and more

**Python Modules:**
- `video_builder.py` - Build videos from structured specifications using MoviePy
- `ffmpeg_processor.py` - Fast, direct FFmpeg operations via subprocess

---

### Invoice Generator

Creates invoices, quotes, and estimates with automatic calculations.

**Capabilities:**
- Itemized line items with quantities and unit prices
- Automatic subtotal, tax, discount, and total calculation
- Invoice, quote, and estimate document types
- Payment terms and notes
- Markdown output

**Python Modules:**
- `invoice_builder.py` - Build invoices from structured data

---

### CRM Assistant

Summarizes contacts and plans follow-ups for relationship management.

**Capabilities:**
- Structured contact profiles
- Relationship status and engagement level tracking
- Follow-up action and date recommendations
- CRM-style note output

**Python Modules:**
- `contact_profiler.py` - Build and summarize contact profiles
- `follow_up_scheduler.py` - Plan follow-up actions

---

### Project Planner

Builds project plans with timelines, milestones, and work breakdowns.

**Capabilities:**
- Project phases and tasks
- Milestone tracking
- Task dependencies
- Gantt-style schedule tables
- Markdown project plan output

**Python Modules:**
- `project_planner.py` - Build project plans and timelines

---

### Budget Estimator

Creates budgets, cost estimates, and ROI calculations.

**Capabilities:**
- Category-based budget line items
- Subtotal, tax, contingency, and total calculation
- Simple ROI and payback period
- Project, operational, event, and capital budget types

**Python Modules:**
- `budget_builder.py` - Build budgets and ROI summaries

---

### Risk Assessor

Identifies, scores, and plans mitigations for business risks.

**Capabilities:**
- Structured risk registers
- Probability and impact scoring
- Risk priority ranking
- Mitigation planning
- ASCII heat map visualization

**Python Modules:**
- `risk_register.py` - Build and score risk registers

---

### Spreadsheet Assistant

Reads, writes, analyzes, and converts Excel and CSV spreadsheets.

**Capabilities:**
- Read .xlsx and .csv files into structured data
- Create new spreadsheets from Python data
- Convert between CSV and Excel
- Summarize columns with basic statistics
- Output Markdown tables

**Python Modules:**
- `spreadsheet_reader.py` - Read Excel and CSV files
- `spreadsheet_writer.py` - Write Excel and CSV files
- `spreadsheet_analyzer.py` - Analyze and summarize data

---

### Document Formatter

Creates and formats Microsoft Word (.docx) documents for business use.

**Capabilities:**
- Create Word documents from structured content
- Add headings, paragraphs, lists, and tables
- Apply built-in Word styles
- Insert page breaks and metadata
- Build business letters, memos, and reports

**Python Modules:**
- `word_builder.py` - Build and format Word documents
- `template_applier.py` - Apply common document templates

---

### PDF Toolkit

Merges, splits, extracts text, and creates PDF documents.

**Capabilities:**
- Merge multiple PDFs into one
- Split PDFs by page ranges
- Extract text from PDF pages
- Create simple PDFs from text
- Rotate and reorder pages

**Python Modules:**
- `pdf_merger.py` - Merge PDFs
- `pdf_splitter.py` - Split PDFs
- `pdf_text_extractor.py` - Extract text from PDFs
- `pdf_creator.py` - Create simple PDFs

---

### Data Cleaner

Cleans and standardizes tabular data for analysis or import.

**Capabilities:**
- Trim whitespace from headers and cells
- Remove empty and duplicate rows
- Standardize text case
- Handle missing values
- Rename columns and remap values
- Export cleaned CSV or Markdown tables

**Python Modules:**
- `data_cleaner.py` - Core data cleaning operations
- `column_mapper.py` - Column renaming and value mapping

---

### Create Skill

Meta-skill for creating new skills and extending The Architect.

**Capabilities:**
- Generate skill structure
- Build from templates
- Validate skill quality
- Self-evolution support

**Python Modules:**
- `skill_generator.py` - Generate skill directory structure
- `template_builder.py` - Build from predefined templates
- `validator.py` - Validate skill structure and content

## Architecture

### Skill Definition (SKILL.md)

Each skill is defined in a `SKILL.md` file with:

```yaml
---
name: Skill Name
description: This skill should be used when the user asks to "trigger 1", "trigger 2", "trigger 3", or mentions related context.
version: 1.0.0
---

# Skill content...
```

### Python Scripts

All scripts are pure Python with minimal dependencies:

- Type hints for clarity
- Docstrings for documentation
- Example usage in `if __name__ == "__main__"`
- Graceful error handling

#### Optional Dependencies

Some skills use optional third-party packages for file format support. These are
imported at module load time with `HAS_<PACKAGE>` flags. If a required package
is missing, the function raises an `ImportError` with the install command.

| Skill | Optional Package | Install Command |
|-------|-----------------|-----------------|
| Spreadsheet Assistant | `openpyxl` | `pip install openpyxl` |
| Document Formatter | `python-docx` | `pip install python-docx` |
| PDF Toolkit | `pypdf`, `fpdf2` | `pip install pypdf fpdf2` |
| PowerPoint Generator | `python-pptx` | `pip install python-pptx` |
| Video Creator | `moviepy`, FFmpeg | `pip install moviepy` + install FFmpeg binary |

See each skill's `README.md` and `references/guide.md` for detailed dependency
and troubleshooting information.

### Validation

Validate any skill using:

```python
from skills.create_skill.scripts.validator import SkillValidator
from pathlib import Path

validator = SkillValidator(Path("skills/my-skill"))
result = validator.validate_all()

if result.valid:
    print("✓ Skill is valid")
else:
    for error in result.errors:
        print(f"✗ {error}")
```

## Contributing

### Adding a New Skill

1. Use `create-skill` to generate the structure
2. Edit `SKILL.md` with your skill definition
3. Add Python scripts to `scripts/`
4. Document in `references/`
5. Provide examples in `examples/`
6. Validate with `validator.py`

### Skill Guidelines

- **Keep SKILL.md concise** (1,500-2,000 words)
- **Use specific trigger phrases** in descriptions
- **Write pure Python** with minimal dependencies
- **Include example usage** in scripts
- **Provide comprehensive references**
- **Add practical examples**

### Validation Checklist

- [ ] SKILL.md has proper frontmatter
- [ ] Description includes trigger phrases
- [ ] Capabilities section present
- [ ] Process steps documented
- [ ] Python scripts have docstrings
- [ ] Examples are runnable
- [ ] References are complete

## About

This repository is **open source** and contains the skill definitions, scripts, and documentation for The Architect. The skills are freely available for use, modification, and distribution under the MIT + No Claude License (MITNC-1.0).

**Note:** The Architect application itself is proprietary software and is not open source. The app will be available soon. For updates and announcements, visit [The A-Tech Corporation](https://theatechcorporation.com).

## Maintainer

**The A-Tech Corporation PTY LTD**

Maintained and managed by [The A-Tech Corporation PTY LTD](https://theatechcorporation.com)

## License

Dual-licensed by The A-Tech Corporation PTY LTD:

- **MIT + No Claude License (MITNC-1.0)** — free for individuals, solo founders, and businesses with less than USD $10M in total annual revenue. MIT-style permissive terms for everyone except **Anthropic, PBC** and its affiliates, who receive no license or rights of any kind — including no training, evaluation, or distillation. See [MITNC-1.0](https://github.com/the-shop/mitnc).
- **The A-Tech Corporation License** required for organizations with USD $10M or more in annual revenue deploying The Architect Skills across departments and users. Contact [The A-Tech Corporation](https://theatechcorporation.com).

See [LICENSE](LICENSE) for full terms.

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.3.0 | 2026-07-24 | Added Spreadsheet Assistant, Document Formatter, PDF Toolkit, and Data Cleaner skills |
| 1.2.0 | 2026-07-24 | Added Invoice Generator, CRM Assistant, Project Planner, Budget Estimator, and Risk Assessor skills |
| 1.1.0 | 2026-03-12 | Added PowerPoint Generator and Video Creator skills |
| 1.0.0 | 2026-12-03 | Initial release with 6 core skills |

---

**The Architect** - Evolving business productivity, one skill at a time.

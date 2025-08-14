# GeoSpatial LLM Orchestrator 🌍

A geospatial analysis system that processes natural language queries using Google Gemini's function calling capabilities.

## Features

- **Natural Language Queries**: Ask questions like "Find agricultural area around Brahmaputra river in Assam"
- **River Database**: 6 major Indian rivers with authentic coordinates (Ganges, Brahmaputra, Yamuna, Krishna, Narmada, Godavari)
- **Fast Analysis**: Optimized mock data approach for sub-second responses
- **Agricultural Focus**: Specialized analysis for agricultural land around water bodies

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Set your Google API key in the code
3. Run: `python main.py`
4. Enter natural language queries like:
   - "Find agricultural area around Ganges river"
   - "Analyze farmland near Krishna river"

## Example Output

```
✅ Agricultural Analysis for Brahmaputra River:
📊 Summary:
• River: Brahmaputra
• Agricultural areas found: 4
• Total agricultural area: 8212.70 km²
• Region analyzed: [91.0, 24.0, 96.0, 27.0]
```

## Technical Stack

- Google Gemini 1.5 Flash (LLM with function calling)
- GeoPandas & Shapely (geospatial processing)
- Python 3.x

## Installation

```bash
pip install -r requirements.txt
```

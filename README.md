# System Diagram

Automatically generate system architecture diagrams and convert between different diagram formats (DOT, PNG, SVG, Draw.io).

## Overview

This project provides a collection of Python scripts to create and convert system architecture diagrams. It leverages popular diagramming libraries to generate visual representations of infrastructure, decision trees, and cloud architectures.

## Features

- **Generate Architecture Diagrams**: Create complex infrastructure diagrams using the `diagrams` library
- **Decision Tree Visualization**: Generate decision tree diagrams using pydot
- **Format Conversion**: Convert diagrams between DOT, SVG, PNG, and Draw.io formats
- **Cloud Provider Support**: Built-in support for AWS components and on-premises infrastructure

## Requirements

- Python >= 3.13
- Dependencies (automatically managed by uv):
  - diagrams >= 0.25.1
  - pillow >= 12.1.0
  - pydot >= 4.0.1

## Installation

This project uses `uv` for dependency management. Install the project dependencies:

```bash
uv sync
```

## Available Scripts

### 1. Advanced On-Premises Architecture (`advanced_onpremise.py`)

Creates a comprehensive web service architecture diagram with on-premises components including:
- Nginx ingress
- gRPC service cluster
- Redis session storage with HA
- PostgreSQL database with HA
- Prometheus/Grafana monitoring
- Kafka/Spark analytics pipeline

**Usage:**
```bash
uv run python advanced_onpremise.py
```

**Output:** `advanced_web_service_with_on-premises.png`

### 2. AWS Grouped Workers (`grouped_workers_01.py`)

Generates a simple AWS architecture diagram showing:
- Elastic Load Balancer
- Multiple EC2 worker instances
- RDS database

**Usage:**
```bash
uv run python grouped_workers_01.py
```

**Output:** `grouped_workers.png`

### 3. Decision Tree Diagram (`decision_tree.py`)

Creates a decision tree visualization with multiple levels of decision nodes.

**Usage:**
```bash
uv run python decision_tree.py
```

**Output:** `decision_tree.dot`, `decision_tree.png`

### 4. DOT to Draw.io Converter (`dot_to_drawio.py`)

Converts DOT format diagrams to Draw.io (diagrams.net) XML format.

**Usage:**
```bash
uv run python dot_to_drawio.py
```

**Input:** `decision_tree.dot`
**Output:** `decision_tree.drawio`

### 5. DOT to SVG Converter (`dot_to_svg.py`)

Converts DOT files to SVG format using graphviz.

**Usage:**
```bash
uv run python dot_to_svg.py
```

**Input:** `decision_tree.dot`
**Output:** `diagram.svg`

### 6. PNG to Draw.io Converter (`png_to_drawio.py`)

Embeds PNG diagrams into Draw.io format for further editing.

**Usage:**
```bash
uv run python png_to_drawio.py
```

**Input:** `grouped_workers.png`
**Output:** `grouped_workers.drawio`

## Project Structure

```
system_diagram/
├── README.md                                    # This file
├── pyproject.toml                               # Project configuration
├── main.py                                      # Main entry point
├── advanced_onpremise.py                        # Complex on-prem architecture diagram
├── grouped_workers_01.py                        # AWS architecture diagram
├── decision_tree.py                             # Decision tree visualization
├── dot_to_drawio.py                             # DOT → Draw.io converter
├── dot_to_svg.py                                # DOT → SVG converter
├── png_to_drawio.py                             # PNG → Draw.io converter
├── *.png                                        # Generated diagram images
├── *.dot                                        # Graphviz DOT files
└── *.drawio                                     # Draw.io diagram files
```

## Usage Examples

### Creating a Custom Architecture Diagram

```python
from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("My Architecture", show=False):
    lb = ELB("Load Balancer")
    workers = [EC2("worker1"), EC2("worker2")]
    db = RDS("Database")

    lb >> workers >> db
```

### Converting Formats

1. Generate a DOT file using pydot or decision_tree.py
2. Convert to Draw.io: `uv run python dot_to_drawio.py`
3. Convert to SVG: `uv run python dot_to_svg.py`

## Output Formats

- **PNG**: Raster images for documentation and presentations
- **DOT**: Graphviz graph description language
- **SVG**: Scalable vector graphics
- **Draw.io**: Editable diagrams in diagrams.net format

## Development

To run the main entry point:

```bash
uv run python main.py
```

## License

This project is for learning purposes.

## Contributing

This is a learning project. Feel free to fork and experiment with different diagram types and conversion utilities.

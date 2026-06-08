# Cosmic Data 🚀🌌

Welcome to the Cosmic Data Observatory

A Python project from the 42 curriculum focused on mastering Pydantic models, validation systems, nested structures, and robust data integrity workflows.

---

# Overview

`Cosmic Data` is a hands-on project designed to teach modern data validation techniques using:

- Pydantic v2
- BaseModel
- Field validation
- custom validators
- nested models
- enums
- structured data integrity systems

The project simulates a futuristic space observatory handling mission data, alien contact reports, and crew management systems while enforcing strict validation rules.

---

# Repository Structure

```bash
cosmic_data_repo/
    Common-core---Cosmic-Data-768f3830-6923-461c-82a7-387a23ded1e1-main/
        ex0/
            space_station.py
        ex1/
            alien_contact.py
        ex2/
            space_crew.py
```

---

# Project Objectives

This project introduces practical data validation architecture used in:

- APIs
- backend systems
- data engineering pipelines
- ETL systems
- scientific applications
- monitoring systems

Students progressively learn how to build safe, maintainable, and strongly validated Python applications using Pydantic v2.

---

# Technologies Used

## Core Technology

- Python 3.10+
- Pydantic 2.x

## Additional Concepts

- Type annotations
- Validation constraints
- Enum systems
- Nested models
- Exception handling
- Structured data processing
- Runtime validation

---

# Exercise 0 — Space Station Data

## Objective

Learn basic Pydantic model creation using `BaseModel` and `Field` validation.

---

## space_station.py

This exercise introduces validation fundamentals through a space station monitoring system.

### Model Features

The `SpaceStation` model validates:

- station identifiers
- station names
- crew sizes
- oxygen levels
- power levels
- maintenance timestamps
- operational status
- optional notes

---

## Validation Rules

The model enforces:

- string length limits
- numeric ranges
- optional field constraints
- datetime parsing
- automatic type conversion

---

## Demonstration

The program:
- creates valid stations
- displays formatted station data
- intentionally creates invalid data
- demonstrates Pydantic error handling

This exercise teaches how Pydantic automatically validates and converts incoming data safely.

---

# Exercise 1 — Alien Contact Logs

## Objective

Master custom validation logic using `@model_validator(mode="after")`.

---

## alien_contact.py

This exercise simulates a galactic alien-contact reporting system with advanced business rules.

---

## ContactType Enum

The project defines multiple contact types:

- radio
- visual
- physical
- telepathic

Enums help restrict values to predefined valid options.

---

## AlienContact Model

The model validates:

- contact identifiers
- timestamps
- locations
- signal strength
- duration
- witness counts
- optional messages
- verification status

---

## Advanced Validation Rules

Custom validation logic includes:

- contact IDs must start with "AC"
- physical encounters require verification
- telepathic contacts require multiple witnesses
- strong signals require received messages

This exercise demonstrates full-model validation beyond simple field checks.

---

## Key Learning

Students learn:
- custom business validation
- model-wide validation logic
- advanced Pydantic workflows
- error reporting systems
- enum-based validation

---

# Exercise 2 — Space Crew Management

## Objective

Learn nested Pydantic models and complex relational validation.

---

## space_crew.py

This exercise builds a mission management system using nested crew structures.

---

## CrewMember Model

Each crew member contains:

- IDs
- names
- ranks
- ages
- specializations
- experience levels
- activity status

---

## SpaceMission Model

The mission model validates:

- mission information
- destinations
- launch dates
- budgets
- crew lists
- mission duration
- mission status

---

## Nested Validation Logic

The system validates mission safety requirements such as:

- mission IDs starting with "M"
- mandatory Commander or Captain presence
- experience requirements for long missions
- active crew member checks

This demonstrates how Pydantic validates deeply nested structures automatically.

---

# Pydantic Concepts Practiced

## BaseModel

Used as the foundation for all validated models.

## Field

Provides:
- validation ranges
- constraints
- descriptions
- defaults

## model_validator

Implements custom business logic after field validation.

The project specifically focuses on modern Pydantic v2 syntax rather than deprecated v1 validators.

---

# Running the Project

## Install Dependencies

```bash
pip install pydantic
```

---

## Run Exercise 0

```bash
python3 space_station.py
```

## Run Exercise 1

```bash
python3 alien_contact.py
```

## Run Exercise 2

```bash
python3 space_crew.py
```

---

# Development Requirements

According to the project subject:

- Python 3.10 or later
- flake8 compliance
- mypy type annotations
- exception-safe validation
- virtual environments
- Pydantic v2 syntax only

The project emphasizes understanding validation architecture rather than simply producing outputs.

---

# Skills Developed

Through this project, students practice:

- data validation
- Pydantic modeling
- custom validators
- nested data structures
- structured APIs
- defensive programming
- type-safe development
- enum systems
- datetime validation
- runtime error handling

---

# Real-World Relevance

The concepts explored in `Cosmic Data` directly apply to:

- FastAPI applications
- backend API validation
- ETL pipelines
- microservices
- configuration systems
- scientific processing tools
- monitoring systems
- enterprise validation workflows

Modern Python backend systems rely heavily on structured validation frameworks like Pydantic.

---

# What I Learned

Through `Cosmic Data`, I learned:

- how Pydantic validates data automatically
- how to build structured validation systems
- how nested models work
- how custom validators enforce business rules
- how enums improve data consistency
- how robust validation improves application reliability
- how to design safer backend architectures

This project significantly improved my understanding of modern Python validation systems and structured data engineering.


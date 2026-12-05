# Library Management System

A professional library management system built as a custom Odoo 20 module.

## Tech Stack

- Odoo 20
- PostgreSQL 16
- Docker & Docker Compose
- Python, XML

## Getting Started

1. Clone this repository
2. Run: docker compose up
3. Open http://localhost:8069 and create a new database
4. The custom modules live in library_mgmt and library_ext
5. In Apps, update the apps list, then install Library Management, then Library Extension

## Overview

The Library Management System is a custom Odoo module built to organize books, authors, categories and loans in one place.

It connects every book to its authors and categories, tracks the book status, and runs the borrowing and returning flow through loans, so the library always knows what is on the shelf and what is out.

## Features

- Book Management
- Author Management with Photo, Biography and Chatter
- Category Management with Color Tags
- Books to Authors and Books to Categories Links
- Computed Fields: Author Count, Book Count and Book Age
- Unique ISBN and Non-Negative Pages Constraints
- Published Date Validation
- Book Status Workflow (Available, Borrowed, Lost)
- Loan Management with Borrow and Return Actions
- Loan Validation against Book Availability
- Library Extension Module with Shelf Location
- Blocking the Deletion of a Borrowed Book
- Search and Filter Views
- Access Rights per Model

## Main Workflow

The basic workflow is:

Book (Available)
→ Loan Created (Draft)
→ Borrow
→ Book Borrowed
→ Return
→ Book Available again

## Module Structure

```text
.
├── library_mgmt/
│   ├── models/
│   ├── security/
│   ├── static/description/
│   ├── views/
│   ├── __init__.py
│   └── __manifest__.py
├── library_ext/
│   ├── models/
│   ├── views/
│   ├── __init__.py
│   └── __manifest__.py
├── docker-compose.yml
├── .gitignore
└── README.md
```

# Documentation (`docs/`)

## Vai trò

Thư mục này chứa tất cả documentation của dự án, bao gồm architecture diagrams, guides, và reference materials.

## Files

### `MLOps architecture.jpeg`
- **Chức năng**: Architecture diagram của MLOps pipeline
- **Content**: Visual representation của training, deployment, và monitoring phases

### `MULTI_MODEL_GUIDE.md`
- **Chức năng**: Hướng dẫn chi tiết về multi-model management
- **Content**:
  - Model catalog system
  - Training multiple models
  - Serving multiple models
  - Workflow management

### `MULTI_MODEL_IMPROVEMENTS.md`
- **Chức năng**: Tóm tắt các cải tiến cho multi-model support
- **Content**: List of improvements, new features, migration guide

### `MODELS_OVERVIEW.md`
- **Chức năng**: Tổng quan về 10 models trong credit workflow
- **Content**:
  - Model descriptions
  - Dependencies
  - Training order
  - Stage distribution

### `TEMPLATE_REVIEW_SUMMARY.md`
- **Chức năng**: Summary của template review
- **Content**: Checklist, statistics, readiness assessment

## Guidelines

### 1. Documentation Standards

**Format**:
- Use Markdown (.md files)
- Include table of contents
- Use clear headings
- Add code examples

**Structure**:
```markdown
# Title

## Overview
## Details
## Examples
## References
```

### 2. Writing Documentation

**Best Practices**:
- Write for target audience
- Use clear language
- Include examples
- Keep updated

**Code Examples**:
- Use syntax highlighting
- Include expected output
- Explain complex code
- Test examples

### 3. Documentation Types

**Architecture Docs**:
- System overview
- Component descriptions
- Data flow
- Diagrams

**User Guides**:
- Step-by-step instructions
- Common use cases
- Troubleshooting
- FAQs

**API Documentation**:
- Endpoint descriptions
- Request/response formats
- Authentication
- Examples

**Reference Docs**:
- Configuration reference
- API reference
- Command reference
- Glossary

### 4. Keeping Docs Updated

- Update docs với code changes
- Review docs regularly
- Remove obsolete content
- Add new information

### 5. Documentation Tools

**Markdown Editors**:
- VS Code với Markdown extensions
- Typora
- Markdown editors

**Diagram Tools**:
- Draw.io
- Mermaid
- PlantUML

**Documentation Generators**:
- Sphinx (Python)
- MkDocs
- Jekyll

## Best Practices

### 1. Organization
- Organize by topic
- Use consistent naming
- Create index/README
- Link related docs

### 2. Accessibility
- Use clear headings
- Add table of contents
- Include navigation
- Search-friendly

### 3. Maintenance
- Review regularly
- Update với changes
- Remove outdated content
- Archive old docs

## Dependencies

- Markdown renderer
- Image viewers
- Documentation tools (optional)


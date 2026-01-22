name: Bug Report
description: Report a bug in the Generative Text Model
labels: ["bug"]

body:
  - type: markdown
    attributes:
      value: "## Bug Report"
  
  - type: textarea
    id: description
    attributes:
      label: "Description"
      description: "Clear description of the bug"
      placeholder: "What went wrong?"
    validations:
      required: true
  
  - type: textarea
    id: reproduce
    attributes:
      label: "Steps to Reproduce"
      description: "Steps to reproduce the behavior"
      placeholder: |
        1. Run the notebook
        2. Execute cell X
        3. See error
    validations:
      required: true
  
  - type: textarea
    id: expected
    attributes:
      label: "Expected Behavior"
      description: "What should happen"
      placeholder: "Expected output or behavior"
    validations:
      required: true
  
  - type: textarea
    id: environment
    attributes:
      label: "Environment"
      description: "Your setup details"
      placeholder: |
        - OS: macOS/Linux/Windows
        - Python version: 3.x
        - TensorFlow version: 2.x
        - GPU: Yes/No
  
  - type: textarea
    id: error
    attributes:
      label: "Error Message"
      description: "Full error traceback if available"
      render: python

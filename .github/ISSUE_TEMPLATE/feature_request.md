name: Feature Request
description: Suggest a feature for the Generative Text Model
labels: ["enhancement"]

body:
  - type: markdown
    attributes:
      value: "## Feature Request"
  
  - type: textarea
    id: problem
    attributes:
      label: "Problem Statement"
      description: "What problem does this solve?"
      placeholder: "Is your feature related to a problem? Describe it."
    validations:
      required: true
  
  - type: textarea
    id: solution
    attributes:
      label: "Proposed Solution"
      description: "How should this feature work?"
      placeholder: "Describe the feature you'd like"
    validations:
      required: true
  
  - type: textarea
    id: alternatives
    attributes:
      label: "Alternative Solutions"
      description: "Other approaches you've considered"
      placeholder: "Any other ways to solve this?"
  
  - type: textarea
    id: examples
    attributes:
      label: "Examples"
      description: "Usage examples for the feature"
      render: python

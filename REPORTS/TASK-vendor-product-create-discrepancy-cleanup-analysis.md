# Analysis

- Vendor create/edit submit buttons allowed repeated clicks while backend create had no replay protection.
- Vendor create validation required a top-level SKU even though backend create allows it to be omitted and auto-allocated.
- Vendor create description validation was weaker than update and could allow effectively empty rich-text content to reach backend validation.
- Backend category authoring-context reads were accessible to authenticated vendors without reusing the same category authority gate as product assignment.

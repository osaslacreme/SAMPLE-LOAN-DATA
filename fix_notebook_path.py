import json
import os

# Paths
input_notebook = r'C:\Users\hp\CascadeProjects\loan_data_visualization.ipynb'
output_notebook = r'C:\Users\hp\CascadeProjects\loan_data_visualization_fixed.ipynb'
correct_data_path = r'C:\Users\hp\Downloads\sample loan data\sample_loan_data.csv'

# Read the notebook
with open(input_notebook, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Update the path in the notebook cells
for cell in notebook['cells']:
    if cell['cell_type'] == 'code' and 'source' in cell:
        # Join the source list into a single string for easier searching
        source_code = ''.join(cell['source'])
        
        # Check if this is the cell that loads the CSV
        if 'pd.read_csv' in source_code and 'sample_loan_data.csv' in source_code:
            # Update the file path
            new_source = []
            for line in cell['source']:
                if 'pd.read_csv' in line and 'sample_loan_data.csv' in line:
                    # Replace the path with the correct one
                    line = line.replace(
                        r'C:\\Users\\hp\\Downloads\\sample_loan_data.csv',
                        correct_data_path.replace('\\', '\\\\')
                    )
                new_source.append(line)
            cell['source'] = new_source

# Save the modified notebook
with open(output_notebook, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=2, ensure_ascii=False)

print(f"Fixed notebook saved to: {output_notebook}")
print(f"Using data from: {correct_data_path}")

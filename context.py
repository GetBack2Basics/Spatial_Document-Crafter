import os
import pandas as pd

def read_readme(project_path):
    """Read the README.md from the project folder.
    
    Returns the file's text, or a placeholder if there's no README.
    """
    readme_path = os.path.join(project_path, "README.md")
    try:
        with open(readme_path, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "(No README.md found in this project.)"
    

def summarize_csvs(project_path):
    """Find CSV files in the project's data folder and summarize each one.
    
    Returns a single string with row counts, column names, and a preview for every CSV found. Returns a note if the folder is missing. 
    """
    data_folder = os.path.join(project_path, "data")

    if not os.path.exists(data_folder):
        return "(No data folder found.)"
    
    summaries = []
    for filename in os.listdir(data_folder):
        if filename.endswith(".csv"):
            file_path = os.path.join(data_folder, filename)
            try:
                df = pd.read_csv(file_path)
                summary = (
                    f"CSV File: {filename}\n"
                    f"Rows: {len(df)}\n"
                    f"Columns: {list(df.columns)}\n"
                    f"Preview:\n{df.head().to_string()}\n"
                )
                summaries.append(summary)
            except Exception as error:
                summaries.append(f"CSV File: {filename} - could not read ({error})")

    if not summaries: 
        return "(No CSV files found in the data folder.)"
    
    return "\n".join(summaries)

def gather_context(project_path="."):
    """Collect README, file list, and CSV summaries into one context string.

    This is the main function other modules call. It returns everything
    GeoPilot needs to know about a project, ready to drop into a prompt.
    """
    readme_text = read_readme(project_path)
    project_files = os.listdir(project_path)
    csv_text = summarize_csvs(project_path)

    context = (
        f"PROJECT README:\n{readme_text}\n\n"
        f"PROJECT FILES:\n{project_files}\n\n"
        f"CSV SUMMARIES:\n{csv_text}\n"
    )
    return context


if __name__ == "__main__":
    print(gather_context())
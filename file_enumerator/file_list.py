import os

reference_dir = 'C:\\Users\\5004064\\source\\repos\\templates'
templates = os.listdir(reference_dir)
print(templates)
print("-----------------------")
projects_dir = 'C:\\Users\\5004064\\source\\repos\\projects'
prj_list = os.listdir(projects_dir)
for project_folder in prj_list:
    this_project_folder=os.path.join(projects_dir,project_folder)
    project_files=os.listdir(this_project_folder)
    print(f"Project: {project_folder}")
    print(project_files)
    for template_filename in templates:
        if not template_filename in project_files:
            print(f"There's no {template_filename}")

import streamlit as st
import os
import zipfile
import tempfile
import shutil


st.title("🚀 Angular Module Generator")


# ---------- HELPERS ----------
def capitalize(name):
    return name[0].upper() + name[1:]


# ---------- MODULE GENERATOR ----------
def create_module(base_name, base_path):

    name_lower = base_name.lower()
    name_cap = capitalize(base_name)

    module_folder = os.path.join(base_path, name_lower)
    os.makedirs(module_folder, exist_ok=True)

    components = [
        ("list", f"{name_lower}list", f"{name_cap}ListComponent"),
        ("add", f"add{name_lower}", f"Add{name_cap}Component"),
        ("edit", f"edit{name_lower}", f"Edit{name_cap}Component")
    ]

    # ---------- COMPONENT FILES ----------
    for _, folder_name, class_name in components:

        folder = os.path.join(module_folder, folder_name)
        os.makedirs(folder, exist_ok=True)

        # HTML
        with open(f"{folder}/{folder_name}.component.html", "w") as f:
            f.write(f"<h1>Hi {class_name} HTML is working</h1>")

        # TS
        ts_content = f"""
import {{ Component }} from '@angular/core';

@Component({{
    selector: 'app-{folder_name}',
    templateUrl: './{folder_name}.component.html'
}})
export class {class_name} {{
    constructor() {{}}
}}
"""
        with open(f"{folder}/{folder_name}.component.ts", "w") as f:
            f.write(ts_content)

    # ---------- MODULE FILE ----------
    module_content = f"""
import {{ NgModule }} from '@angular/core';
import {{ CommonModule }} from '@angular/common';
import {{ RouterModule }} from '@angular/router';
import {{ SharedModule }} from 'src/app/shared/shared.module';
import {{ FormsModule }} from '@angular/forms';
import {{ NgSelectModule }} from '@ng-select/ng-select';
import {{ DatePickerModule }} from '@syncfusion/ej2-angular-calendars';
import {{ NgxSmartModalModule }} from 'ngx-smart-modal';

import {{ {name_cap}ListComponent }} from './{name_lower}list/{name_lower}list.component';
import {{ Edit{name_cap}Component }} from './edit{name_lower}/edit{name_lower}.component';
import {{ Add{name_cap}Component }} from './add{name_lower}/add{name_lower}.component';

@NgModule({{
    declarations: [
        {name_cap}ListComponent,
        Edit{name_cap}Component,
        Add{name_cap}Component
    ],
    imports: [
        CommonModule,
        FormsModule,
        NgSelectModule,
        DatePickerModule,
        NgxSmartModalModule.forRoot(),
        RouterModule.forChild([
            {{ path: '', component: {name_cap}ListComponent }},
            {{ path: 'add', component: Add{name_cap}Component }},
            {{ path: 'edit', component: Edit{name_cap}Component }}
        ]),
        SharedModule
    ]
}})
export class {name_cap}Module {{}}
"""

    with open(f"{module_folder}/{name_lower}.module.ts", "w") as f:
        f.write(module_content)

    return module_folder


# ---------- ZIP CREATOR ----------
def create_zip(folder_path, zip_path):

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(folder_path):
            for file in files:
                full_path = os.path.join(root, file)
                arcname = os.path.relpath(full_path, os.path.dirname(folder_path))
                zipf.write(full_path, arcname)


# ---------- UI ----------
module_name = st.text_input("Enter Module Name")

if st.button("Generate + Download ZIP"):

    if not module_name:
        st.warning("Enter module name first")

    else:
        # temp directory (auto removable)
        temp_dir = tempfile.mkdtemp()

        try:
            folder = create_module(module_name, temp_dir)

            zip_path = os.path.join(temp_dir, f"{module_name}.zip")
            create_zip(folder, zip_path)

            with open(zip_path, "rb") as f:
                st.download_button(
                    label="⬇️ Download ZIP",
                    data=f,
                    file_name=f"{module_name}.zip",
                    mime="application/zip"
                )

        finally:
            # auto delete temp files
            shutil.rmtree(temp_dir, ignore_errors=True)
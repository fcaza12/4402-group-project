# Vibecoded TKinter Gui
import os
import sqlite3
import subprocess
import sys
import tkinter as tk
from tkinter import ttk, messagebox

import database

GENDER_CHOICES = ["", "M", "F"]

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Runs scripts/runtests.py as a module (so it can import database/seed) and keeps
# the console open afterwards so the output can be read.
RUN_TESTS_CODE = """
import runpy, traceback
try:
    runpy.run_module('scripts.runtests', run_name='__main__')
except Exception:
    traceback.print_exc()
input('\\nPress Enter to close...')
"""

PATIENT_COLUMNS = ("ID", "Name", "Date of birth", "Email", "Gender")
DOCTOR_COLUMNS = ("ID", "Name", "Date of birth", "Email", "Gender", "Salary", "Department")
DEPT_COLUMNS = ("Name", "Building wing", "Budget")


def genderToInt(value):
    if value == "M":
        return 1
    if value == "F":
        return 0
    return None


def genderToText(isMale):
    if isMale is None:
        return ""
    return "Male" if isMale else "Female"


def patientRow(p: database.Patient):
    return (p.patient_id, p.patient_name, p.patient_dob, p.patient_email, genderToText(p.patient_is_male))


def doctorRow(d: database.Doctor):
    return (d.doctor_id, d.doctor_name, d.doctor_dob, d.doctor_email, genderToText(d.doctor_is_male),
            d.doctor_salary, getattr(d, "doctor_dept", ""))


def deptRow(d: database.Dept):
    return (d.dept_name, d.dept_building_wing, d.dept_budget)


# ---------------------------------------------------------------- input dialog

class FormDialog(tk.Toplevel):
    """Modal form. fields is a list of (key, label) or (key, label, choices).
    Blank entries come back as None. result is None if cancelled."""

    def __init__(self, parent, title, fields, note=None):
        super().__init__(parent)
        self.title(title)
        self.transient(parent)
        self.resizable(False, False)
        self.result = None
        self.vars = {}

        body = ttk.Frame(self, padding=12)
        body.pack(fill="both", expand=True)

        row = 0
        if note:
            ttk.Label(body, text=note, foreground="gray").grid(row=row, column=0, columnspan=2, sticky="w", pady=(0, 8))
            row += 1

        first = None
        for field in fields:
            key, label = field[0], field[1]
            choices = field[2] if len(field) > 2 else None
            editable = field[3] if len(field) > 3 else False
            ttk.Label(body, text=label).grid(row=row, column=0, sticky="w", padx=(0, 8), pady=3)
            var = tk.StringVar()
            if choices:
                widget = ttk.Combobox(body, textvariable=var, values=choices,
                                      state="normal" if editable else "readonly", width=37, height=20)
            else:
                widget = ttk.Entry(body, textvariable=var, width=40)
            widget.grid(row=row, column=1, sticky="ew", pady=3)
            first = first or widget
            self.vars[key] = var
            row += 1

        buttons = ttk.Frame(body)
        buttons.grid(row=row, column=0, columnspan=2, sticky="e", pady=(10, 0))
        ttk.Button(buttons, text="Cancel", command=self.destroy).pack(side="right")
        ttk.Button(buttons, text="OK", command=self.submit).pack(side="right", padx=(0, 6))

        self.bind("<Return>", lambda e: self.submit())
        self.bind("<Escape>", lambda e: self.destroy())
        if first:
            first.focus_set()

        self.centerOver(parent)
        self.grab_set()
        self.wait_window()

    def centerOver(self, parent):
        self.withdraw()  # hide until positioned so it doesn't flash in the corner
        self.update_idletasks()
        w, h = self.winfo_reqwidth(), self.winfo_reqheight()
        x = parent.winfo_rootx() + (parent.winfo_width() - w) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - h) // 2
        self.geometry(f"+{max(x, 0)}+{max(y, 0)}")
        self.deiconify()

    def submit(self):
        self.result = {key: (var.get().strip() or None) for key, var in self.vars.items()}
        self.destroy()


# ---------------------------------------------------------------- main app

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hospital Database")
        self.geometry("1000x600")
        self.minsize(800, 450)
        self.current = None
        self.showRoleScreen()

    # ------------------------------------------------ screens

    def clearScreen(self):
        if self.current is not None:
            self.current.destroy()

    def showRoleScreen(self):
        self.clearScreen()
        frame = ttk.Frame(self, padding=40)
        frame.pack(expand=True)
        self.current = frame

        ttk.Label(frame, text="Who are you?", font=("Segoe UI", 18, "bold")).pack(pady=(0, 20))
        for text, actions in (("Receptionist", self.receptionistActions()),
                              ("Administrator", self.administratorActions()),
                              ("Doctor", self.doctorActions())):
            ttk.Button(frame, text=text, width=25,
                       command=lambda t=text, a=actions: self.showActionScreen(t, a)).pack(pady=4)
        ttk.Button(frame, text="Exit", width=25, command=self.destroy).pack(pady=(20, 0))

    def showActionScreen(self, role, actions):
        self.clearScreen()
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="both", expand=True)
        self.current = frame

        # left: scrollable column of action buttons
        leftOuter = ttk.Frame(frame)
        leftOuter.pack(side="left", fill="y", padx=(0, 10))
        canvas = tk.Canvas(leftOuter, highlightthickness=0, borderwidth=0)
        leftScroll = ttk.Scrollbar(leftOuter, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=leftScroll.set)
        leftScroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="y")
        left = ttk.Frame(canvas)
        canvas.create_window((0, 0), window=left, anchor="nw")

        def onLeftResize(event):
            canvas.configure(scrollregion=canvas.bbox("all"), width=left.winfo_reqwidth())
        left.bind("<Configure>", onLeftResize)
        self.bindMouseWheel(canvas, canvas)

        ttk.Label(left, text=f"{role} options", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))
        for text, command in actions:
            ttk.Button(left, text=text, command=lambda c=command: self.run(c)).pack(fill="x", pady=1)
        ttk.Button(left, text="Back", command=self.showRoleScreen).pack(fill="x", pady=(12, 0))

        right = ttk.Frame(frame)
        right.pack(side="left", fill="both", expand=True)
        header = ttk.Frame(right)
        header.pack(fill="x", pady=(0, 8))
        self.resultTitle = ttk.Label(header, text="Results", font=("Segoe UI", 12, "bold"))
        self.resultTitle.pack(side="left")
        self.refreshButton = ttk.Button(header, text="⟳ Refresh", state="disabled",
                                        command=lambda: self.run(self.refresh))
        self.refreshButton.pack(side="right")
        self.lastView = None

        tableFrame = ttk.Frame(right)
        tableFrame.pack(fill="both", expand=True)
        self.table = ttk.Treeview(tableFrame, show="headings")
        yScroll = ttk.Scrollbar(tableFrame, orient="vertical", command=self.table.yview)
        xScroll = ttk.Scrollbar(tableFrame, orient="horizontal", command=self.table.xview)
        self.table.configure(yscrollcommand=yScroll.set, xscrollcommand=xScroll.set)
        self.table.grid(row=0, column=0, sticky="nsew")
        yScroll.grid(row=0, column=1, sticky="ns")
        xScroll.grid(row=1, column=0, sticky="ew")
        tableFrame.rowconfigure(0, weight=1)
        tableFrame.columnconfigure(0, weight=1)
        # the table already scrolls with the wheel natively; add shift+wheel for left/right
        self.table.bind("<Shift-MouseWheel>",
                        lambda e: (self.table.xview_scroll(self.wheelSteps(e), "units"), "break")[1])

    def refresh(self):
        if self.lastView is not None:
            self.showTable(*self.lastView)

    @staticmethod
    def wheelSteps(event):
        return int(-event.delta / 120) or (-1 if event.delta > 0 else 1)

    def bindMouseWheel(self, area, target):
        """Scroll target with the mouse wheel while the cursor is anywhere over area,
        including over the buttons inside it."""
        if not hasattr(self, "wheelAreas"):
            self.wheelAreas = {}
            self.bind_all("<MouseWheel>", self.onMouseWheel, add="+")
        self.wheelAreas[str(area)] = target

    def onMouseWheel(self, event):
        widget = self.winfo_containing(event.x_root, event.y_root)
        while widget is not None:
            target = self.wheelAreas.get(str(widget))
            if target is not None and target.winfo_exists():
                target.yview_scroll(self.wheelSteps(event), "units")
                return
            widget = widget.master

    def showTable(self, title, columns, loadRows):
        """loadRows is a function returning the rows, so Refresh can re-run the query."""
        rows = loadRows()
        self.lastView = (title, columns, loadRows)
        self.refreshButton.config(state="normal")
        self.resultTitle.config(text=f"{title}: {len(rows)} result{'' if len(rows) == 1 else 's'}")
        self.table.delete(*self.table.get_children())
        self.table["columns"] = columns
        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=120, anchor="w")
        for row in rows:
            self.table.insert("", "end", values=row)

    # ------------------------------------------------ role menus

    def receptionistActions(self):
        return [
            ("Display patient", self.displayPatient),
            ("Display doctor", self.displayDoctor),
            ("Display department", self.displayDepartment),
            ("Patients treated by doctor", self.displayPatientsOfDoctor),
            ("All departments", self.displayAllDepartments),
            ("Does doctor treat patient?", self.displayDoctorTreatsPatient),
            ("All patients", self.displayAllPatients),
            ("All doctors", self.displayAllDoctors),
        ]

    def administratorActions(self):
        return [
            ("Add patient", self.addPatient),
            ("Update patient", self.updatePatient),
            ("Remove patient", self.removePatient),
            ("Add doctor", self.addDoctor),
            ("Update doctor", self.updateDoctor),
            ("Remove doctor", self.removeDoctor),
            ("Add department", self.addDepartment),
            ("Remove department", self.removeDepartment),
            ("Display patient", self.displayPatient),
            ("Display doctor", self.displayDoctor),
            ("Display department", self.displayDepartment),
            ("All departments", self.displayAllDepartments),
            ("Patients treated by doctor", self.displayPatientsOfDoctor),
            ("Does doctor treat patient?", self.displayDoctorTreatsPatient),
            ("All patients", self.displayAllPatients),
            ("All doctors", self.displayAllDoctors),
            ("Clear database", self.clearDatabase),
            ("Reseed database", self.reseedDatabase),
            ("Run tests (new console)", self.runTests),
        ]

    def doctorActions(self):
        return [
            ("Start treating patient", self.startTreating),
            ("Stop treating patient", self.stopTreating),
            ("Patients treated by doctor", self.displayPatientsOfDoctor),
            ("Does doctor treat patient?", self.displayDoctorTreatsPatient),
            ("Display patient", self.displayPatient),
            ("Display doctor", self.displayDoctor),
            ("Display department", self.displayDepartment),
            ("All departments", self.displayAllDepartments),
            ("All patients", self.displayAllPatients),
            ("All doctors", self.displayAllDoctors),
        ]

    # ------------------------------------------------ helpers

    def run(self, action):
        try:
            action()
        except (ValueError, TypeError):
            messagebox.showerror("Invalid input", "Invalid input.", parent=self)
        except sqlite3.Error as e:
            messagebox.showerror("Database error", str(e), parent=self)

    def form(self, title, fields, note=None):
        return FormDialog(self, title, fields, note).result

    def patientLabel(self, patientID):
        return f"{database.grabPatient(patientID).patient_name} (#{patientID})"

    def doctorLabel(self, doctorID):
        return f"{database.grabDoctor(doctorID).doctor_name} (#{doctorID})"

    def memberChoices(self, label):
        """Dropdown entries like '12 - Jane Doe' for an ID field."""
        if label == "Patient ID":
            return [f"{p.patient_id} - {p.patient_name}" for p in database.listOfPatients()]
        if label == "Doctor ID":
            return [f"{d.doctor_id} - {d.doctor_name}" for d in database.listOfDoctors()]
        return None

    def askId(self, title, *labels):
        """Ask for one or more integer IDs, picked from a list of members (or typed).
        Returns a list of ints, or None if cancelled."""
        result = self.form(title, [(label, label, self.memberChoices(label), True) for label in labels])
        if result is None:
            return None
        # accept either a picked '12 - Jane Doe' entry or a bare typed ID
        return [int((result[label] or "").split(" - ")[0]) for label in labels]

    def askDepartment(self, title):
        """Pick a department name from a list. Returns the name, or None if cancelled/blank."""
        names = [d.dept_name for d in database.listofDepartments()]
        result = self.form(title, [("name", "Department name", names, True)])
        if result is None:
            return None
        return result["name"]

    def patientForm(self, title, note=None) -> database.Patient | None:
        r = self.form(title, [
            ("name", "Name"),
            ("email", "Email"),
            ("dob", "Date of birth (YYYY-MM-DD)"),
            ("gender", "Gender", GENDER_CHOICES),
        ], note)
        if r is None:
            return None
        p = database.Patient()
        p.patient_name = r["name"]
        p.patient_email = r["email"]
        p.patient_dob = r["dob"]
        p.patient_is_male = genderToInt(r["gender"])
        return p

    def doctorForm(self, title, note=None) -> database.Doctor | None:
        deptNames = [""] + [d.dept_name for d in database.listofDepartments()]
        r = self.form(title, [
            ("name", "Name"),
            ("email", "Email"),
            ("dob", "Date of birth (YYYY-MM-DD)"),
            ("gender", "Gender", GENDER_CHOICES),
            ("dept", "Department", deptNames),
            ("salary", "Salary"),
        ], note)
        if r is None:
            return None
        d = database.Doctor()
        d.doctor_name = r["name"]
        d.doctor_email = r["email"]
        d.doctor_dob = r["dob"]
        d.doctor_is_male = genderToInt(r["gender"])
        d.doctor_dept = r["dept"]
        d.doctor_salary = int(r["salary"]) if r["salary"] is not None else None
        return d

    # ------------------------------------------------ patient actions

    def addPatient(self):
        p = self.patientForm("Add patient")
        if p is None:
            return
        p = database.insertPatient(p)
        messagebox.showinfo("Added", f"Added patient {p.patient_name} (#{p.patient_id}).", parent=self)

    def updatePatient(self):
        ids = self.askId("Update patient", "Patient ID")
        if ids is None:
            return
        database.grabPatient(ids[0])  # raises if the ID is not valid
        p = self.patientForm("Update patient", note="Leave a field blank to keep it.")
        if p is None:
            return
        p.patient_id = ids[0]
        database.updatePatient(p)
        self.showTable("Patient", PATIENT_COLUMNS, lambda id=ids[0]: [patientRow(database.grabPatient(id))])

    def removePatient(self):
        ids = self.askId("Remove patient", "Patient ID")
        if ids is None:
            return
        if not database.patientExists(ids[0]):
            messagebox.showerror("Not found", "No patient with that ID.", parent=self)
            return
        label = self.patientLabel(ids[0])  # look up the name before it's deleted
        database.deletePatient(ids[0])
        messagebox.showinfo("Removed", f"Removed patient {label}.", parent=self)

    def displayPatient(self):
        ids = self.askId("Display patient", "Patient ID")
        if ids is None:
            return
        self.showTable("Patient", PATIENT_COLUMNS, lambda id=ids[0]: [patientRow(database.grabPatient(id))])

    def displayAllPatients(self):
        self.showTable("All patients", PATIENT_COLUMNS, lambda: [patientRow(p) for p in database.listOfPatients()])

    # ------------------------------------------------ doctor actions

    def addDoctor(self):
        d = self.doctorForm("Add doctor")
        if d is None:
            return
        d = database.insertDoctor(d)
        messagebox.showinfo("Added", f"Added doctor {d.doctor_name} (#{d.doctor_id}).", parent=self)

    def updateDoctor(self):
        ids = self.askId("Update doctor", "Doctor ID")
        if ids is None:
            return
        database.grabDoctor(ids[0])  # raises if the ID is not valid
        d = self.doctorForm("Update doctor", note="Leave a field blank to keep it.")
        if d is None:
            return
        d.doctor_id = ids[0]
        database.updateDoctor(d)
        self.showTable("Doctor", DOCTOR_COLUMNS, lambda id=ids[0]: [doctorRow(database.grabDoctor(id))])

    def removeDoctor(self):
        ids = self.askId("Remove doctor", "Doctor ID")
        if ids is None:
            return
        if not database.doctorExists(ids[0]):
            messagebox.showerror("Not found", "No doctor with that ID.", parent=self)
            return
        label = self.doctorLabel(ids[0])  # look up the name before it's deleted
        database.deleteDoctor(ids[0])
        messagebox.showinfo("Removed", f"Removed doctor {label}.", parent=self)

    def displayDoctor(self):
        ids = self.askId("Display doctor", "Doctor ID")
        if ids is None:
            return
        self.showTable("Doctor", DOCTOR_COLUMNS, lambda id=ids[0]: [doctorRow(database.grabDoctor(id))])

    def displayAllDoctors(self):
        # listOfDoctors doesn't load departments, so the column is left blank
        self.showTable("All doctors", DOCTOR_COLUMNS, lambda: [doctorRow(d) for d in database.listOfDoctors()])

    # ------------------------------------------------ department actions

    def addDepartment(self):
        r = self.form("Add department", [
            ("name", "Name"),
            ("wing", "Building wing"),
            ("budget", "Budget"),
        ])
        if r is None:
            return
        dept = database.Dept()
        dept.dept_name = r["name"]
        dept.dept_building_wing = r["wing"]
        dept.dept_budget = int(r["budget"])
        database.insertDept(dept)
        messagebox.showinfo("Added", f"Added department {dept.dept_name}.", parent=self)

    def removeDepartment(self):
        name = self.askDepartment("Remove department")
        if name is None:
            return
        if not database.departmentExists(name):
            messagebox.showerror("Not found", "No department with that name.", parent=self)
            return
        try:
            database.deleteDepartment(name)
        except sqlite3.IntegrityError:
            messagebox.showerror("Can't remove",
                                 "Can't delete a department that still has doctors. Reassign them first.",
                                 parent=self)
            return
        messagebox.showinfo("Removed", f"Removed department {name}.", parent=self)

    def displayDepartment(self):
        name = self.askDepartment("Display department")
        if name is None:
            return
        if not database.departmentExists(name):
            messagebox.showerror("Not found", "No department with that name.", parent=self)
            return
        self.showTable("Department", DEPT_COLUMNS, lambda name=name: [deptRow(database.getDepartment(name))])

    def displayAllDepartments(self):
        self.showTable("All departments", DEPT_COLUMNS, lambda: [deptRow(d) for d in database.listofDepartments()])

    # ------------------------------------------------ treats actions

    def startTreating(self):
        ids = self.askId("Start treating", "Doctor ID", "Patient ID")
        if ids is None:
            return
        docID, patID = ids
        if not database.doctorExists(docID) or not database.patientExists(patID):
            messagebox.showerror("Not found", "Doctor or patient ID is not valid.", parent=self)
            return
        if database.doctorTreatsPatient(patID, docID):
            messagebox.showinfo("No change", "Doctor already treats this patient.", parent=self)
            return
        database.doctorNowTreatsPatient(patID, docID)
        messagebox.showinfo("Done", f"Doctor {self.doctorLabel(docID)} now treats patient {self.patientLabel(patID)}.", parent=self)

    def stopTreating(self):
        ids = self.askId("Stop treating", "Doctor ID", "Patient ID")
        if ids is None:
            return
        docID, patID = ids
        if not database.doctorTreatsPatient(patID, docID):
            messagebox.showinfo("No change", "Doctor doesn't treat this patient.", parent=self)
            return
        database.doctorNoLongerTreatsPatient(patID, docID)
        messagebox.showinfo("Done", f"Doctor {self.doctorLabel(docID)} no longer treats patient {self.patientLabel(patID)}.", parent=self)

    def displayPatientsOfDoctor(self):
        ids = self.askId("Patients treated by doctor", "Doctor ID")
        if ids is None:
            return
        if not database.doctorExists(ids[0]):
            messagebox.showerror("Not found", "No doctor with that ID.", parent=self)
            return
        docID = ids[0]
        self.showTable(f"Patients of doctor {self.doctorLabel(docID)}", PATIENT_COLUMNS,
                       lambda: [patientRow(p) for p in database.getPatientsTreatedByDoctor(docID)])

    def displayDoctorTreatsPatient(self):
        ids = self.askId("Does doctor treat patient?", "Doctor ID", "Patient ID")
        if ids is None:
            return
        docID, patID = ids
        doc, pat = self.doctorLabel(docID), self.patientLabel(patID)  # raises if either ID is invalid
        if database.doctorTreatsPatient(patID, docID):
            answer = f"Yes, doctor {doc} treats patient {pat}."
        else:
            answer = f"No, doctor {doc} does not treat patient {pat}."
        messagebox.showinfo("Does doctor treat patient?", answer, parent=self)

    # ------------------------------------------------ admin

    def clearDatabase(self):
        if not messagebox.askyesno("Clear database", "Delete ALL data? This can't be undone.", parent=self):
            return
        database.clearDatabase()
        self.table.delete(*self.table.get_children())
        messagebox.showinfo("Cleared", "Database cleared.", parent=self)


    def reseedDatabase(self):
        if not messagebox.askyesno("Reseed database",
                                   "Replace ALL data with freshly seeded sample data? This can't be undone.",
                                   parent=self):
            return
        import seed  # imported here so the app still opens if faker isn't installed
        self.config(cursor="watch")
        self.update_idletasks()
        try:
            seed.seedDB()
        finally:
            self.config(cursor="")
        self.refresh()
        messagebox.showinfo("Reseeded", "Database reseeded.", parent=self)

    def runTests(self):
        if not messagebox.askyesno("Run tests",
                                   "The tests reseed the database before each test, replacing ALL current data. "
                                   "Run them?", parent=self):
            return
        subprocess.Popen([sys.executable, "-c", RUN_TESTS_CODE], cwd=PROJECT_ROOT,
                         creationflags=getattr(subprocess, "CREATE_NEW_CONSOLE", 0))

def run():
    app = App()
    app.mainloop()

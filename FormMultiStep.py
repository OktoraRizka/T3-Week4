# Nama  : Oktora Rizka Arifin
# NIM   : F1D02410145
# Kelas : 6C

import sys
import re
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton,
    QFormLayout, QMessageBox, QDateEdit, QComboBox, QTextEdit, QProgressBar 
)

from PySide6.QtCore import Signal

class ValidatedLineEdit(QLineEdit):
    """"Custom QlineEdit dengan validasi real-time"""

    Validation_changed = Signal(bool)

    def __init__(self, validator_func=None, error_message=""):
        super().__init__()
        self.validator_func = validator_func
        self.error_message = error_message
        self.is_valid = False

        # Connect textChanged ke validasi
        self.textChanged.connect(self.validate)

    def validate(self):
        if self.validator_func:
            self.is_valid = self.validator_func(self.text())
            self.update_style()
            self.Validation_changed.emit(self.is_valid)

    def update_style(self):
        if len(self.text()) == 0:
            self.setStyleSheet("border: 1px solid #2ecc71; background-color: #f0fff4;")
        elif self.is_valid:
            self.setStyleSheet("""
                QLineEdit {
                    border: 1px solid #2ecc71; 
                    background-color: #f0fff4;
                }
            """)
        else:
            self.setStyleSheet("""
                QLineEdit {
                    border: 1px solid #e74c3c;
                    background-color: #fff5f5;
                }
            """)
            
class RegistrationForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Registrasi")
        self.setMinimumWidth(400)
        self.setStyleSheet("""
            QLineEdit, QDateEdit, QComboBox, QTextEdit{
                background-color:#f0fff4;
                border: 1px solid #2ecc71;
                padding: 10px;
                border-radius: 5px;
            }
            

            QPushButton {
                background-color:#2980b9;
                color: #ffffff;
                padding: 10px;
            }
                           
            QPushButton:hover {
                background-color: #3498db;
            }

            QPushButton:pressed {
                background-color: #1f618d;
            }

            * {
            background-color: #f5f6fa;
            color : #2c3e50;
            }        
            
        """)
        self.setup_ui()
        self.setup_connections()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)

        # ======= Progress Bar ========
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #27ae60;
            }
        """)
        layout.addWidget(self.progress_bar)

        form_layout = QFormLayout()

    # ======= Step 1 ========

        # Label Step 1
        self.labelS1 = QLabel()
        self.labelS1.setText("STEP 1")
        self.labelS1.setStyleSheet("background-color:#3498db; font-weight: bold; color: #ffffff; padding: 10px;border-radius: 5px;font-size: 14px;qproperty-alignment: AlignCenter;")


        # Nama field
        self.nama_input = ValidatedLineEdit(
            validator_func=self.validate_nama,
            error_message="Hanya huruf"
        )
        self.nama_input.setPlaceholderText("Masukan Nama")
        self.nama_error = QLabel()
        self.nama_error.setStyleSheet("color: #e74c3c; font-size:11px")

        # Tanggal Lahir
        self.tglLahir_input = QDateEdit()
        self.tglLahir_input.setCalendarPopup(True)

        # Jenis Kelamin
        self.JenisK_input = QComboBox()
        self.JenisK_input.addItems(["Laki-laki", "Perempuan"])

    # ======= Step 2 ========

        # Label Step 2
        self.labelS2 = QLabel()
        self.labelS2.setText("STEP 2")
        self.labelS2.setStyleSheet("background-color:#3498db; font-weight: bold; color: #ffffff; padding: 10px;border-radius: 5px;font-size: 14px;qproperty-alignment: AlignCenter;")

        # Email field
        self.email_input = ValidatedLineEdit(
            validator_func=self.validate_email,
            error_message="Format email tidak valid"
        )
        self.email_input.setPlaceholderText("contoh@gmail.com")
        self.email_error = QLabel()
        self.email_error.setStyleSheet("color: #e74c3c; font-size: 11px")

        # Telepon field
        self.telepon_input = ValidatedLineEdit(
            validator_func=self.validate_telepon,
            error_message="Harus berisi angka"
        )
        self.telepon_input.setPlaceholderText("Masukan nomor Telepon")
        self.telepon_error = QLabel()
        self.telepon_error.setStyleSheet("color: #e74c3c; font-size: 11px")

        # Alamat
        self.alamat_input = QTextEdit()

    # ======= Step 3 ========

        # Label Step 2
        self.labelS3 = QLabel()
        self.labelS3.setText("STEP 3")
        self.labelS3.setStyleSheet("background-color:#3498db; font-weight: bold; color: #ffffff; padding: 10px;border-radius: 5px;font-size: 14px;qproperty-alignment: AlignCenter;")

        # Username field
        self.username_input = ValidatedLineEdit(
            validator_func=self.validate_username,
            error_message="Username minimal 4 karakter, hanya huruf dan angka"
        )
        self.username_input.setPlaceholderText("Minimal 4 karakter")
        self.username_error = QLabel()
        self.username_error.setStyleSheet("color: #e74c3c; font-size: 11px;")
        
        # Password field
        self.password_input = ValidatedLineEdit(
            validator_func=self.validate_password,
            error_message="Password minimal 8 karakter, harus ada huruf dan angka"
        )
        self.password_input.setPlaceholderText("Minimal 8 karakter")
        self.password_error = QLabel()
        self.password_error.setStyleSheet("color: #e74c3c; font-size: 11px;")

        # Password Strength indicator
        self.strength_label = QLabel("Kekuatan: -")
        
        # Confirm passowrd field
        self.confirm_input = ValidatedLineEdit(
            validator_func=self.validate_confirm,
            error_message="Password tidak sesuai"
        )
        self.confirm_input.setPlaceholderText("Ulangi Passowrd")
        self.confirm_input.setEchoMode(QLineEdit.Password)
        self.confirm_error = QLabel()
        self.confirm_error.setStyleSheet("color: #e74c3c; font-size: 11px;")

        # Add to Form Layput
        form_layout.addWidget(self.labelS1)
        form_layout.addRow("Nama:", self.nama_input)
        form_layout.addRow("", self.nama_error)
        form_layout.addRow("Tanggal Lahir",self.tglLahir_input)
        form_layout.addRow("Jenis Kelamin",self.JenisK_input)
        form_layout.addWidget(self.labelS2)
        form_layout.addRow("Email:",self.email_input)
        form_layout.addRow("", self.email_error)
        form_layout.addRow("Telepon:",self.telepon_input)
        form_layout.addRow("", self.telepon_error)
        form_layout.addRow("Alamat:",self.alamat_input)
        form_layout.addWidget(self.labelS3)
        form_layout.addRow("Username:",self.username_input)
        form_layout.addRow("", self.username_error)
        form_layout.addRow("Password:",self.password_input)
        form_layout.addRow("", self.password_error)
        form_layout.addRow("Konfirmasi:",self.confirm_input)
        form_layout.addRow("", self.confirm_error)


        layout.addLayout(form_layout)

        # Submit button
        self.submit_btn = QPushButton("Daftar")
        self.submit_btn.setEnabled(False)
        self.submit_btn.setStyleSheet("""
             QpushButton {
                background-color: #3498db;
                color: white;
                padding: 10px;
                border: none;                    
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:diasble {
                background-color: #bdc3c7;
            }
            QpushButton:hover:!disable {
                background-color: #2980b9;
            }
        """)
        layout.addWidget(self.submit_btn)
    
    def setup_connections(self):
        self.nama_input.Validation_changed.connect(self.check_form)
        self.email_input.Validation_changed.connect(self.check_form)
        self.telepon_input.Validation_changed.connect(self.check_form)
        self.username_input.Validation_changed.connect(self.check_form)
        self.password_input.Validation_changed.connect(self.check_form)
        self.confirm_input.Validation_changed.connect(self.check_form)

        self.nama_input.Validation_changed.connect(self.update_progress)
        self.email_input.Validation_changed.connect(self.update_progress)
        self.telepon_input.Validation_changed.connect(self.update_progress)
        self.username_input.Validation_changed.connect(self.update_progress)
        self.password_input.Validation_changed.connect(self.update_progress)
        self.confirm_input.Validation_changed.connect(self.update_progress)

        # Cek Password Strength 
        self.password_input.textChanged.connect(self.check_password_strength)

        # Validasi Password
        self.password_input.textChanged.connect(self.confirm_input.validate)

        # Error Message Display
        self.nama_input.Validation_changed.connect(
            lambda valid: self.show_error(self.nama_error, self.nama_input, valid)
        )
        self.email_input.Validation_changed.connect(
            lambda valid: self.show_error(self.email_error, self.email_input, valid)
        )
        self.telepon_input.Validation_changed.connect(
            lambda valid: self.show_error(self.telepon_error, self.telepon_input, valid)
        )
        self.username_input.Validation_changed.connect(
            lambda valid: self.show_error(self.username_error, self.username_input, valid)
        )
        self.password_input.Validation_changed.connect(
            lambda valid: self.show_error(self.password_error, self.password_input, valid)
        )
        self.confirm_input.Validation_changed.connect(
            lambda valid: self.show_error(self.confirm_error, self.confirm_input, valid)
        )

        # Submit action
        self.submit_btn.clicked.connect(self.submit_form)

    # ======== VALIDATOR FUNCTION ========

    def validate_nama(self, text):
        return len(text) > 0 and text.isalnum()
    
    def validate_email(self, text):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, text))

    def validate_telepon(self, text):
        if text.isdigit():
            return True
        else:
            return False

    def validate_username(self, text):
        return len(text) >= 4 and text.isalnum()
    
    def validate_password(self, text):
        has_letter = any(c.isalpha() for c in text)
        has_digit = any(c.isdigit() for c in text)
        return len(text) >= 8 and has_letter and has_digit
    
    def validate_confirm(self, text):
        return text == self.password_input.text() and len(text) > 0
    
    def check_password_strength(self, text):
        if len(text) == 0:
            self.strength_label.setText("Kekuatan: -")
            self.strength_label.setStyleSheet("")
            return
        
        score = 0
        if len(text) >= 8: score += 1
        if len(text) >= 12: score += 1
        if any(c.isupper() for c in text): score += 1 
        if any(c.islower() for c in text): score += 1 
        if any(c.isdigit() for c in text): score += 1 
        if any(c in "!@#$%^&*" for c in text): score += 1

        if score <= 2:
            self.strength_label.setText("Kekuatan Lemah")
            self.strength_label.setStyleSheet("color: #e74c3c")
        elif score <= 4:
            self.strength_label.setText("Kekuatan Sedang")
            self.strength_label.setStyleSheet("color: #f39c12")
        else:
            self.strength_label.setText("Kekuatan Kuat")
            self.strength_label.setStyleSheet("color: #27ae60")

    def show_error(self, label, input_field, is_valid):
        if len(input_field.text()) == 0:
            label.setText("")
        elif not is_valid:
            label.setText(input_field.error_message)
        else:
            label.setText("")

    def check_form(self):
        all_valid = (
            self.username_input.is_valid and
            self.email_input.is_valid and
            self.password_input.is_valid and
            self.confirm_input.is_valid
        )
        self.submit_btn.setEnabled(all_valid)

    def submit_form(self):
        review_text = (
            f"DATA ANDA SAAT INI:\n\n"
            f"--- INFORMASI PRIBADI ---\n"
            f"Nama: {self.nama_input.text()}\n"
            f"Tanggal Lahir: {self.tglLahir_input.date().toString('dd-MM-yyyy')}\n"
            f"Jenis Kelamin: {self.JenisK_input.currentText()}\n\n"
            f"--- KONTAK & ALAMAT ---\n"
            f"Email: {self.email_input.text()}\n"
            f"Telepon: {self.telepon_input.text()}\n"
            f"Alamat: {self.alamat_input.toPlainText()}\n\n"
            f"--- AKUN ---\n"
            f"Username: {self.username_input.text()}\n\n"
            f"Apakah data di atas sudah benar?"
        )

        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Review Data Registrasi")
        msg_box.setText(review_text)
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg_box.setDefaultButton(QMessageBox.No)
        
        # response  user
        respon = msg_box.exec()

        if respon == QMessageBox.Yes:
            QMessageBox.information(
                self,
                "Berhasil",
                f"Registrasi berhasil!\nUsername: {self.username_input.text()} telah terdaftar."
            )
        else:
            pass

    def update_progress(self):
        progress = 0
        if self.nama_input.is_valid:
            progress += 33
            
        if self.email_input.is_valid and self.telepon_input.is_valid:
            progress += 33
            
        if self.username_input.is_valid and self.password_input.is_valid and self.confirm_input.is_valid:
            progress = 100
            
        self.progress_bar.setValue(progress)

    def check_form(self):
        all_valid = (
            self.nama_input.is_valid and 
            self.username_input.is_valid and
            self.email_input.is_valid and
            self.telepon_input.is_valid and
            self.password_input.is_valid and
            self.confirm_input.is_valid
        )
        self.submit_btn.setEnabled(all_valid)
        self.update_progress()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RegistrationForm()
    window.show()
    sys.exit(app.exec())
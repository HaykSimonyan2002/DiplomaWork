import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton,
    QTextEdit, QLabel, QStackedWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPalette, QColor, QFont
from LivanshtainNaiveBayes import combined_correction


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Տեքստի Ուղղում")
        self.setGeometry(100, 100, 800, 600)
        self.setStyleSheet("background-color: #f0f4f7;")

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.main_menu = MainMenu(self)
        self.text_correction = TextCorrectionPage(self)
        self.instructions = InstructionsPage(self)

        self.stack.addWidget(self.main_menu)
        self.stack.addWidget(self.text_correction)
        self.stack.addWidget(self.instructions)

        self.stack.setCurrentWidget(self.main_menu)


class MainMenu(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout()
        layout.setSpacing(20)

        self.btn_correct_text = QPushButton("Ուղղել Տեքստը")
        self.btn_correct_text.setStyleSheet(self.button_style())
        self.btn_correct_text.clicked.connect(self.open_text_correction)
        layout.addWidget(self.btn_correct_text)

        self.btn_instructions = QPushButton("Օգտագործման Ուղեցույց")
        self.btn_instructions.setStyleSheet(self.button_style())
        self.btn_instructions.clicked.connect(self.open_instructions)
        layout.addWidget(self.btn_instructions)

        self.btn_exit = QPushButton("Ելք")
        self.btn_exit.setStyleSheet(self.button_style())
        self.btn_exit.clicked.connect(sys.exit)
        layout.addWidget(self.btn_exit)

        self.setLayout(layout)

    def button_style(self):
        return """
            QPushButton {
                font-size: 18px;
                background-color: #5A9BD5;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #4a89c1;
            }
        """

    def open_text_correction(self):
        self.main_window.stack.setCurrentWidget(self.main_window.text_correction)

    def open_instructions(self):
        self.main_window.stack.setCurrentWidget(self.main_window.instructions)


class TextCorrectionPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout()
        layout.setSpacing(15)

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("✍Մուտքագրեք տեքստը այստեղ...")
        self.input_text.setStyleSheet("font-size: 16px;")
        layout.addWidget(self.input_text)

        self.correct_button = QPushButton("Ուղղել Տեքստը")
        self.correct_button.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                background-color: #4CAF50;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.correct_button.clicked.connect(self.correct_text)
        layout.addWidget(self.correct_button)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet("font-size: 16px; background-color: #eef2f5;")
        layout.addWidget(self.output_text)

        self.back_button = QPushButton("Վերադառնալ")
        self.back_button.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                background-color: #FF7043;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #f0623b;
            }
        """)
        self.back_button.clicked.connect(self.go_back)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

    def correct_text(self):
        text = self.input_text.toPlainText()
        if not text.strip():
            self.output_text.setPlainText("Խնդրում ենք մուտքագրել տեքստ:")
            return

        corrected_text = combined_correction(text)
        self.output_text.setPlainText(corrected_text)

    def go_back(self):
        self.main_window.stack.setCurrentWidget(self.main_window.main_menu)


class InstructionsPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout()

        self.label = QLabel("""Ուղղեցույց:
        
Ծրագրի հիմնական էջը ունի երեք հիմնական կոճակներ, մենք այժմ գտնվում 
ենք «Օգտագործման Ուղեցույց» էջում՝ 


«Օգտագործման Ուղեցույց» - Այստեղ մանրաասն պատմվում է այս ծրագրի մասին: 
                          Կա «Վերադառնալ» կոճակ, որով գնում ենք առաջին էջ:\n

«Ուղղել Տեքստը» - Այս էջը կարող ենք ասել ամենակարևոր էջն է: Այն բաժանված 
                  է երկու տեքստային հատվածի, առաջինում ներմուծում ենք հայերեն 
                  տեքստը, երկրորդ հատվածում «Ուղղել Տեքստը» կոճակին սեխմելով 
                  ստանում ենք սխալները ուղղած տարբերակը: Ալգորիթմը ստեղծված 
                  է այնպես, որ երբ Լիվենշտեյնի հեռավորությունը մեծ է լինում 2-ից, 
                  գործի է անցնում Multinomial Naïve Bayes մոդելը: Այստեղ նույնպես
                  կա «Վերադառնալ» կոճակը, որով գնում ենք առաջին էջ:\n

«Ելք» - Այս կոճակը փակում է ամբողջ ծրագիրը: Իդեպ մինչև ծրագիրը չփակվի «Ելք» կոճակով, 
        մուտքագրված տեքստը և ուղղված արդյունքը չեն կորի: Սա հնարավորություն է տալիս 
        խուսափել ինֆորմացիայի անցանկալի կորստից:\n

Խնդիրների դեպքում կարող եք կապնվել support@hayk.com էլ հասցեին:
""")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("font-size: 18px;")
        layout.addWidget(self.label)

        self.back_button = QPushButton("Վերադառնալ")
        self.back_button.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                background-color: #FF7043;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #f0623b;
            }
        """)
        self.back_button.clicked.connect(self.go_back)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

    def go_back(self):
        self.main_window.stack.setCurrentWidget(self.main_window.main_menu)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
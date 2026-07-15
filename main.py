import sys
import requests
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSpacerItem,
    QSizePolicy,
)
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt



class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        # --- Top header ---
        self.title_label = QLabel("Weather App", self)
        self.subtitle_label = QLabel("Real-time weather", self)

        # --- City input row ---
        self.city_input = QLineEdit(self)
        self.city_input.setPlaceholderText("Enter city name (e.g., London)")
        self.get_weather_button = QPushButton("Get Weather", self)

        # --- Weather display ---
        self.emoji = QLabel(self)
        self.tempreture = QLabel(self)
        self.description = QLabel(self)

        # --- Status / error message ---
        self.status_label = QLabel("", self)

        self.initUI()


    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setGeometry(850, 550, 800, 320)

        # Fix backslashes for Windows path
        self.setWindowIcon(QIcon(r"C:\TURBOC3\Projects\pyflie\ywachgui.jpg"))

        self.setMinimumWidth(520)

        root = QVBoxLayout()
        root.setSpacing(10)
        root.setContentsMargins(20, 20, 20, 20)

        # --- Header --- (single row, not a separate card to reduce clutter)
        header = QFrame(self)
        header.setObjectName("header")
        header.setFrameShape(QFrame.StyledPanel)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(16, 10, 16, 10)
        header_layout.setSpacing(10)

        self.title_label.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        self.title_label.setObjectName("title")
        font1 = QFont("Calibri", 22, QFont.Bold)
        self.title_label.setFont(font1)

        self.subtitle_label.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        self.subtitle_label.setObjectName("subtitle")
        font2 = QFont("Calibri", 12)
        self.subtitle_label.setFont(font2)

        header_layout.addWidget(self.title_label)
        header_layout.addWidget(self.subtitle_label)
        header_layout.addStretch(1)

        # --- Main card ---
        card = QFrame(self)
        card.setObjectName("card")
        card.setFrameShape(QFrame.StyledPanel)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(12)
        card_layout.setContentsMargins(16, 16, 16, 16)

        # City row
        city_row = QHBoxLayout()
        city_row.setSpacing(10)

        self.city_input.setObjectName("cityinput")
        self.city_input.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.city_input.setMinimumHeight(38)

        self.get_weather_button.setObjectName("webutton")
        self.get_weather_button.setCursor(Qt.PointingHandCursor)
        self.get_weather_button.setMinimumHeight(38)

        city_row.addWidget(self.city_input, 1)
        city_row.addWidget(self.get_weather_button, 0)

        # Result row (clean and centered)
        result_row = QHBoxLayout()
        result_row.setSpacing(24)

        left = QVBoxLayout()
        left.setSpacing(4)
        self.tempreture.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.tempreture.setObjectName("temprat")

        self.description.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.description.setObjectName("decrpt")

        left.addWidget(self.tempreture)
        left.addWidget(self.description)

        right = QVBoxLayout()
        right.setSpacing(6)
        self.emoji.setAlignment(Qt.AlignCenter)
        self.emoji.setObjectName("emoji")
        right.addWidget(self.emoji)

        result_row.addLayout(left, 2)
        result_row.addLayout(right, 1)

        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setObjectName("status")
        self.status_label.setWordWrap(True)

        card_layout.addLayout(city_row)
        card_layout.addLayout(result_row)
        card_layout.addWidget(self.status_label)
        
        root.addWidget(header)
        root.addWidget(card)


        self.setLayout(root)

        self.get_weather_button.clicked.connect(self.weathern)
        self.city_input.returnPressed.connect(self.weathern)

        self.setStyleSheet("""
            QWidget{
                background-color: #0b1633;
                color: #eaf1ff;
                font-family: Calibri;
            }
            QFrame#header{
                background: rgba(20, 39, 92, 0.85);
                border-radius: 16px;
                border: 1px solid rgba(255,255,255,0.12);
            }
            QFrame#card{
                background: rgba(20, 39, 92, 0.70);
                border-radius: 16px;
                border: 1px solid rgba(255,255,255,0.12);
            }
            QLineEdit#cityinput{
                background: rgba(255,255,255,0.10);
                border: 1px solid rgba(255,255,255,0.18);
                border-radius: 12px;
                padding: 10px 12px;
                font-size: 18px;
                color: #ffffff;
            }
            QLineEdit#cityinput:focus{
                border: 1px solid rgba(120, 180, 255, 0.9);
            }
            QPushButton#webutton{
                background-color: #3b82f6;
                border: none;
                border-radius: 12px;
                padding: 10px 14px;
                font-size: 18px;
                font-weight: bold;
                color: white;
            }
            QPushButton#webutton:hover{
                background-color: #2563eb;
            }
            QLabel#temprat{
                font-size: 66px;
                font-weight: 700;
            }
            QLabel#emoji{
                font-size: 96px;
                font-family: "Segoe UI Emoji";
            }
            QLabel#decrpt{
                font-size: 24px;
                color: #dbeafe;
            }
            QLabel#subtitle{
                color: #c7d7ff;
            }
            QLabel#title{
                color: #ffffff;
            }

            QLabel#status{
                font-size: 16px;
                color: #fecaca;
                padding-top: 4px;
            }
        """)


    def weathern(self):
        api_key = "809510bd96c070a8e6019c8b9aab54f0"
        cityb = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={cityb}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.disweather(data)  # Changed from print(data)
            else:
                # Changed from print("City not found")
                self.diserr("City not found")

        except requests.exceptions.HTTPError as error:
            match response.status_code:
                case 400:
                    self.diserr("Bad request\nPlease check your input")
                case 401:
                    self.diserr("Unauthorized\n Please check your API key")
                case 403:
                    self.diserr("Forbidden\n Access is denied")
                case 404:
                    self.diserr("City not found")
                case 500:
                    self.diserr(
                        "Internal server error\n Please try again later")
                case 502:
                    self.diserr("Bad gateway\n Please try again later")
                case 503:
                    self.diserr("Service unavailable\n Please try again later")
                case 504:
                    self.diserr("Gateway Timeout\n no response")
                case _:
                    self.diserr(f"HTTP error occured \n {error}")

        except requests.exceptions.ConnectionError:
            self.diserr("Connection error\n check your internet connection")

        except requests.exceptions.Timeout:
            self.diserr("Timeout error\n Please try again later")

        except requests.exceptions.TooManyRedirects:
            self.diserr("Too many redirects\n Please try again later")
        except requests.exceptions.RequestException as err1:
            self.diserr(f"Request Error \n {err1}")

    def diserr(self, message):
        self.tempreture.setStyleSheet("font-size:20px")
        self.tempreture.setText("")
        self.emoji.clear()
        self.description.clear()
        self.status_label.setText(message)


    def disweather(self, data):
        self.tempreture.setStyleSheet("font-size:75px")
        tempk = data["main"]["temp"]
        tempc = tempk - 273.15
        descrp = data["weather"][0]["description"]
        weatherid = data["weather"][0]["id"]

        self.status_label.setText("")
        self.tempreture.setText(f"{tempc:.0f}°c")
        self.emoji.setText(self.emo(weatherid))
        self.description.setText(descrp)


    @staticmethod
    def emo(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "☔"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())

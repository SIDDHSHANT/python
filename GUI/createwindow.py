import sys
from PyQt5.QtWidgets import QApplication , QMainWindow,QLabel
from PyQt5.QtGui import QFont, QIcon
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first GUI")
        self.setGeometry(100,100,600,400)#(x,y,width,height)
        self.setWindowIcon(QIcon("GUI/24557-2560x1700-desktop-hd-demon-slayer-kimetsu-no-yaiba-background-image.jpg"))
        label = QLabel("Hello",self)
        label.setGeometry(200,150,200,50)
        label.setFont(QFont("Arial",20))
        label.setStyleSheet("color:#3e7396;"
                            "background-color:#599dba;"
                            )
def main():
    app=QApplication(sys.argv)
    Window = MainWindow()
    Window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
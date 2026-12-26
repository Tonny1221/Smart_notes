from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QInputDialog, QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QTextEdit, QLineEdit, QListWidget, QHBoxLayout, QMessageBox
import json


def show_note():
    if list_text.selectedItems():
        name = list_text.selectedItems()[0].text()
        print(name)
        list_tags.clear()
        for note in notes_list:
            if note[0] == name:
                print(note)
                big_text.setText(note[1])
                for tags in note[2]:
                    list_tags.addItem(tags)
                

        
        

def add_notes():
    note_name, ok = QInputDialog.getText(
        main, 'Добавить заметку', 'Название заметки:'
    )
    if ok and note_name != '':
        note = list()
        note = [note_name, '', []]
        notes_list.append(note)
        list_text.addItem(note[0])
        filename = str(len(notes_list)-1)+'.txt'
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(note[0]+'\n'+'\n'+'\n')
        

def save_notes():
    if list_text.selectedItems():
        name = list_text.selectedItems()[0].text()
        full_t = big_text.toPlainText()
        i = 0
        for note in notes_list:
            filename = str(i)+'.txt'
            if note[0] == name:
                note[1] = full_t
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(name+'\n')
                    file.write(full_t+'\n')
            i += 1
                    
    else:
        error = QMessageBox()
        error.setWindowTitle('Ошибка!')
        error.setText('Заметка для сохранения не выбрана!')
        error.exec_() 

def del_notes():
    pass
        

def add_tag():
    pass

def del_tag():
    pass

def search_tag():
    pass



app = QApplication([])
main = QWidget()
main.setWindowTitle('Умные заметки')
main.resize(600, 500)


notes = QLabel('Список заметок')
add_note = QPushButton()
add_note.setText('Создать заметку')
del_note = QPushButton()
del_note.setText('Удалить заметку')
save_note = QPushButton()
save_note.setText('Сохранить заметку')

tags = QLabel('Список тегов')
add_tags = QPushButton()
add_tags.setText('Добавить к заметке')
del_tags = QPushButton()
del_tags.setText('Открепить от заметки')
search_tags = QPushButton()
search_tags.setText('Искать заметки по тегу')

list_text = QListWidget()
list_tags = QListWidget()
big_text = QTextEdit()
tag = QLineEdit()
tag.setPlaceholderText('Введите тег...')


h_line = QHBoxLayout()
v1 = QVBoxLayout()
v2 = QVBoxLayout()
h1 = QHBoxLayout()
h2 = QHBoxLayout()


v1.addWidget(big_text)
v2.addWidget(notes)
v2.addWidget(list_text)
v2.addLayout(h1)
h1.addWidget(add_note)
h1.addWidget(del_note)
v2.addWidget(save_note)


v2.addWidget(tags)
v2.addWidget(list_tags)
v2.addWidget(tag)
v2.addLayout(h2)
h2.addWidget(add_tags)
h2.addWidget(del_tags)
v2.addWidget(search_tags)

h_line.addLayout(v1)
h_line.addLayout(v2)
main.setLayout(h_line)


list_text.itemClicked.connect(show_note)
add_note.clicked.connect(add_notes)
del_note.clicked.connect(del_notes)
save_note.clicked.connect(save_notes)
add_tags.clicked.connect(add_tag)
del_tags.clicked.connect(del_tag)
search_tags.clicked.connect(search_tag)

notes_list = []
num_name = 0

while True:
    filename = str(num_name)+'.txt'
    try:
        with open(filename, "r", encoding='utf-8') as file:
            lines = file.readlines()
            note = []
            tags_text = []
            n = 0
            for line in lines:
                if n < 2:
                    note.append(line.replace('\n', ''))
                if n >= 2:
                    note.append(line.replace('\n', '').split())
                n += 1
            if len(note) < 3:
                note.append([])
            
            notes_list.append(note)
            
        num_name += 1

    except IOError:
        break
for note in notes_list:
    list_text.addItem(note[0])


main.show()
app.exec_()
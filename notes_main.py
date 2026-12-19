from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QInputDialog, QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QTextEdit, QLineEdit, QListWidget, QHBoxLayout, QMessageBox
import json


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


def show_note():
    if list_text.selectedItems():
        name = list_text.selectedItems()[0].text()
        big_text.setText(notes_list[name]['текст'])
        list_tags.clear()
        list_tags.addItems(notes_list[name]['теги'])


notes_list = {
    'Добро пожаловать!': {
        'текст' : 'В этом приложении можно создавать заметки с тегами',
        'теги' : ['Умные заметки','инструкция']
    }
}

h_line.addLayout(v1)
h_line.addLayout(v2)

with open('notes.json', 'r', encoding='utf-8') as file:
    notes_list = json.load(file)
    print(notes_list)


def add_notes():
    
    note_name, ok = QInputDialog.getText(
        main, 'Добавить заметку', 'Название заметки:'
    )
    if ok and note_name != '':
        notes_list[note_name] = {'текст' : '', 'теги' : []}
        list_text.addItem(note_name) 

def save_notes():
    if list_text.selectedItems():
        name = list_text.selectedItems()[0].text()
        full_t = big_text.toPlainText()
        notes_list[name]['текст'] = full_t
        
        with open('notes.json', 'w', encoding='utf-8') as file:
            json.dump(notes_list, file)
    else:
        error = QMessageBox()
        error.setWindowTitle('Ошибка!')
        error.setText('Заметка для сохранения не выбрана!')
        error.exec_() 

def del_notes():
    if list_text.selectedItems():
        name = list_text.selectedItems()[0].text()
        del notes_list[name]
        list_text.clear()
        list_text.addItems(notes_list)
        with open('notes.json', 'w', encoding='utf-8') as file:
            json.dump(notes_list, file)
        big_text.clear()
        list_tags.clear()
    else:
        error = QMessageBox()
        error.setWindowTitle('Ошибка!')
        error.setText('Заметка для удаления не выбрана!')
        error.exec_()
        

def add_tag():
    if list_text.selectedItems():
        key = list_text.selectedItems()[0].text()
        tag_text = tag.text()
        if tag_text != '' and not tag in notes_list[key]['теги']:
            notes_list[key]['теги'].append(tag_text)
            list_tags.addItem(tag_text)
            tag.clear()
            with open('notes.json', 'w', encoding='utf-8') as file:
                json.dump(notes_list, file, sort_keys=True)
    else:
        error = QMessageBox()
        error.setWindowTitle('Ошибка!')
        error.setText('Заметка для добавления тега не выбрана!')
        error.exec_()

def del_tag():
    if list_tags.selectedItems() and list_text.selectedItems():
        key = list_text.selectedItems()[0].text()
        tag_name = list_tags.selectedItems()[0].text()
        notes_list[key]['теги'].remove(tag_name)
        list_tags.clear()
        list_tags.addItems(notes_list[key]['теги'])
        with open('notes.json', 'w', encoding='utf-8') as file:
            json.dump(notes_list, file, sort_keys=True)
    else:
        error = QMessageBox()
        error.setWindowTitle('Ошибка!')
        error.setText('Тег для удаления не выбран!')
        error.exec_()

def search_tag():
    if search_tags.text() == 'Искать заметки по тегу':
        search = tag.text()
        notes_filtered = []
        for note in notes_list:
            if search in notes_list[note]['теги']:
                notes_filtered.append(note) 
        list_text.clear()
        for notes in notes_filtered:
            list_text.addItem(notes)
        search_tags.setText('Сбросить поиск')
    elif search_tags.text() == 'Сбросить поиск':
        tag.clear()
        list_text.clear()
        for notes in notes_list:
            list_text.addItem(notes)
        search_tags.setText('Искать заметки по тегу')


list_text.addItems(notes_list)
list_text.itemClicked.connect(show_note)
add_note.clicked.connect(add_notes)
del_note.clicked.connect(del_notes)
save_note.clicked.connect(save_notes)
add_tags.clicked.connect(add_tag)
del_tags.clicked.connect(del_tag)
search_tags.clicked.connect(search_tag)
main.setLayout(h_line)
main.show()
app.exec_()

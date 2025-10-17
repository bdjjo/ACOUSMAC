from PyQt5.QtWidgets import QColorDialog

def choose_color(window):
    color = QColorDialog.getColor()
    if color.isValid():
        window.selected_color = color.name()  # Mettre à jour la couleur sélectionnée
        update_color_display(window, window.selected_color)  # Mettre à jour l'affichage
        window.plot_function()  # Redessiner la courbe avec la nouvelle couleur

def update_color_display(window, color):
    # Mettre à jour l'affichage de la couleur actuelle
    window.color_display.setStyleSheet(f"background-color: {color};")

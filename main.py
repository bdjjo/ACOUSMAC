import sys
import gestion_fichier, form, visual, calcul
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QFileDialog, QLabel, QLineEdit, QHBoxLayout, \
    QMessageBox, QPushButton, QGroupBox, QInputDialog, QComboBox
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QSize
import os
import sys

def resource_path(relative_path):
    """Renvoie le chemin absolu à une ressource depuis le répertoire d'exécution ou le dossier source"""
    try:
        base_path = sys._MEIPASS  # Chemin temporaire pour les fichiers dans l'exécutable PyInstaller
    except AttributeError:
        base_path = os.path.abspath(".")  # Chemin pour les fichiers locaux

    return os.path.join(base_path, relative_path)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AcousMac")

        # Création du layout principal
        layout = QVBoxLayout()
        global_layout = QHBoxLayout()
        canvas_layout = QVBoxLayout()
        tools_layout = QHBoxLayout()
        form_layout = QHBoxLayout()

        self.form_group = QGroupBox("Paramètres")  # Titre par défaut
        self.form_group.setStyleSheet("border: 1px solid black; padding: 10px;")  # Style du groupe
        self.form_group.mouseDoubleClickEvent = self.change_title  # Permettre le changement de titre

        # Régler la largeur du layout des inputs
        entry_widget = QWidget()
        entry_widget.setFixedWidth(300)
        entry_widget.setMaximumHeight(550)

        tools_widget = QWidget()
        tools_widget.setFixedWidth(300)

        # Ajout de la barre de menus à partir de form.py
        menu_bar = form.create_menu_bar(self, gestion_fichier)
        global_layout.setMenuBar(menu_bar)

        # Création des champs de saisie des valeurs avec label
        self.densite_input = QLineEdit()
        self.densite_input.setFixedWidth(100)
        self.create_input_row(layout, "Densité (kg/m3)", self.densite_input)

        self.porosite_input = QLineEdit()
        self.porosite_input.setFixedWidth(100)
        self.create_input_row(layout, "Porosité (%)", self.porosite_input)

        self.resistivite_input = QLineEdit()
        self.resistivite_input.setFixedWidth(100)
        self.create_input_row(layout, "Résistivité à l'écoulement (Pas/m3)", self.resistivite_input)

        self.epaisseur_input = QLineEdit()
        self.epaisseur_input.setFixedWidth(100)
        self.create_input_row(layout, "Epaisseur (mm)", self.epaisseur_input)

        self.permeabilite_input = QLineEdit()
        self.permeabilite_input.setFixedWidth(100)
        self.create_input_row(layout, "Perméabilité thermique (m2)", self.permeabilite_input)

        self.plage1_input = QLineEdit()
        self.plage1_input.setFixedWidth(100)
        self.create_input_row(layout, "Plage de Fréquences 1 (Hz)", self.plage1_input)

        self.plage2_input = QLineEdit()
        self.plage2_input.setFixedWidth(100)
        self.create_input_row(layout, "Plage de Fréquences 2 (Hz)", self.plage2_input)


        # Bouton pour choisir la couleur
        self.color_button = QPushButton("Choisir la Couleur")
        self.color_button.clicked.connect(lambda: visual.choose_color(self))

        # Label pour montrer la couleur actuelle
        self.color_display = QLabel()
        self.color_display.setFixedSize(50, 50)
        visual.update_color_display(self, "blue")  # Couleur par défaut

        # Disposition horizontale pour le bouton et l'affichage de la couleur
        color_layout = QHBoxLayout()
        color_layout.addWidget(self.color_button)
        color_layout.addWidget(self.color_display)

        # Bouton de calcul avec icône
        self.plot_button = QPushButton()
        self.plot_button.setIcon(QIcon(resource_path("icons/play-button.png")))
        self.plot_button.setToolTip("Calculer")
        self.plot_button.setIconSize(QSize(32, 32))
        self.plot_button.clicked.connect(self.plot_function)

        # Créer un widget pour le graphique
        self.canvas = FigureCanvas(plt.Figure())
        canvas_layout.addWidget(self.canvas)

        # Bouton de réinitialisation avec icône
        self.cancel_button = QPushButton()
        self.cancel_button.setIcon(QIcon(resource_path("icons/refresh.png")))
        self.cancel_button.setToolTip("Réinitialiser")
        self.cancel_button.setIconSize(QSize(32, 32))
        self.cancel_button.clicked.connect(self.reset_all)  # Connexion correcte


        # Bouton d'exportation avec icône
        self.export_button = QPushButton()
        self.export_button.setIcon(QIcon(resource_path("icons/text.png")))
        self.export_button.setToolTip("Exporter en PNG")
        self.export_button.setIconSize(QSize(32, 32))
        self.export_button.clicked.connect(lambda: gestion_fichier.export_graph_png(self))

       

        # Ajout des widgets au layout
        tools_layout.addWidget(self.plot_button)
        tools_layout.addWidget(self.cancel_button)
        tools_layout.addWidget(self.export_button)

        tools_widget.setLayout(tools_layout)
        layout.addLayout(form_layout)
        layout.addLayout(color_layout)
        layout.addWidget(tools_widget)

        # Encapsulation
        entry_widget.setLayout(layout)

        # Ajout des sous Layout
        global_layout.addWidget(entry_widget)
        global_layout.addLayout(canvas_layout)

        # Appliquer le layout à la fenêtre principale
        self.setLayout(global_layout)

        # Initialiser la couleur sélectionnée
        self.selected_color = "blue"

    def create_input_row(self, layout, label_text, input_widget):
        # Créer une ligne pour le label et le champ de saisie
        h_layout = QHBoxLayout()
        label = QLabel(label_text)
        h_layout.addWidget(label)
        h_layout.addWidget(input_widget)
        layout.addLayout(h_layout)

    def change_title(self, event):
        new_title, ok = QInputDialog.getText(self, "Modifier le titre", "Nouveau titre:", text=self.form_group.title())
        if ok and new_title:
            self.form_group.setTitle(new_title)

    def clear_plot(self):
        """Méthode pour réinitialiser complètement le graphique."""
        # Effacer tous les axes de la figure
        self.canvas.figure.clf()  # Méthode plus directe pour nettoyer tous les tracés
        ax = self.canvas.figure.add_subplot(111)
        ax.set_title("Courbe du Coefficient d'absorption du CEB")
        ax.set_xlabel("Plage de Fréquence")
        ax.set_ylabel("Coefficients d'absorption")
        ax.set_xlim(0, 1000)  # Limites par défaut à ajuster si besoin
        ax.set_ylim(0, 1)     # Limites par défaut à ajuster si besoin
        self.canvas.draw_idle()  # Assure le redessin immédiat


    def reset_all(self):
        form.reset_fields(self)  # Réinitialise les champs de saisie
        self.clear_plot()        # Réinitialise le graphique


    def plot_function(self):
        try:
            densite = float(self.densite_input.text())
            porosite = float(self.porosite_input.text()) / 100
            resistivite = float(self.resistivite_input.text())
            epaisseur = float(self.epaisseur_input.text()) / 1000
            permeabilite = float(self.permeabilite_input.text())
            plage_1 = float(self.plage1_input.text())
            plage_2 = float(self.plage2_input.text())

            x = np.linspace(plage_1, plage_2, 100)
            y = calcul.coef_ab(x, resistivite, porosite, permeabilite)

            self.canvas.figure.clear()
            ax = self.canvas.figure.add_subplot(111)
            ax.plot(x, y, color=self.selected_color)
            ax.set_title('Courbe du Coefficient d\'absorption du CEB')
            ax.set_xlabel('Plage de Fréquence')
            ax.set_ylabel("Coefficients d'absorption")
            ax.set_xlim(plage_1, plage_2)
            self.canvas.draw()

        except ValueError:
            QMessageBox.warning(self, "Erreur", "Veuillez entrer des valeurs valides.")


# Créer une instance de QApplication
app = QApplication(sys.argv)

# Créer et afficher la fenêtre principale
window = MainWindow()
window.show()
window.clear_plot()

# Exécuter l'application
sys.exit(app.exec_())

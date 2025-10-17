from PyQt5.QtWidgets import QFileDialog, QMessageBox
import json, csv

def load_file(parent):
    # Ouvrir un dialogue pour charger un fichier
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getOpenFileName(parent, "Charger un fichier", "",
                                               "Tous les fichiers (*);;Fichiers texte (*.txt);;Fichiers CSV (*.csv)",
                                               options=options)
    if file_name:
        # Logique pour traiter le fichier chargé
        QMessageBox.information(parent, "Fichier chargé", f"Fichier chargé: {file_name}")

def save_file(parent):
    # Ouvrir un dialogue pour enregistrer un fichier
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getSaveFileName(parent, "Enregistrer un fichier", "",
                                               "Tous les fichiers (*);;Fichiers texte (*.txt);;Fichiers CSV (*.csv)",
                                               options=options)
    if file_name:
        # Logique pour enregistrer les données dans le fichier
        QMessageBox.information(parent, "Fichier enregistré", f"Fichier enregistré: {file_name}")

def show_documentation(parent):
    # Afficher un message ou ouvrir un fichier de documentation
    QMessageBox.information(parent, "Documentation", "AcousMac est une application d'analyse acoustique permettant de calculer et de visualiser divers paramètres acoustiques, tels que la densité, la porosité, la résistivité, la perméabilité thermique et les plages de fréquences. Conçue pour être simple d'utilisation, l'application offre une interface intuitive et des graphiques interactifs..")

def save_configuration(window, config_data):
    # Ouvrir un dialogue pour choisir où enregistrer le fichier
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getSaveFileName(window, "Enregistrer la configuration", "",
                                               "Fichiers JSON (*.json);;Tous les fichiers (*)",
                                               options=options)
    if file_name:
        try:
            # Sauvegarder les données de configuration dans un fichier JSON
            with open(file_name, 'w') as file:
                json.dump(config_data, file, indent=4)
            QMessageBox.information(window, "Succès", f"Configuration sauvegardée dans {file_name}")
        except Exception as e:
            QMessageBox.warning(window, "Erreur", f"Une erreur est survenue lors de l'enregistrement : {str(e)}")


def load_file(parent):
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getOpenFileName(parent, "Charger un fichier", "",
                                               "Tous les fichiers (*);;Fichiers texte (*.txt);;Fichiers CSV (*.csv)",
                                               options=options)
    if file_name:
        with open(file_name, 'r') as file:
            data = json.load(file)
            # Charger les valeurs dans les champs
            parent.densite_input.setText(str(data.get('densite', '')))
            parent.porosite_input.setText(str(data.get('porosite', '')))
            parent.resistivite_input.setText(str(data.get('resistivite', '')))
            parent.epaisseur_input.setText(str(data.get('epaisseur', '')))
            parent.permeabilite_input.setText(str(data.get('permeabilite', '')))
            parent.plage1_input.setText(str(data.get('plage_1', '')))
            parent.plage2_input.setText(str(data.get('plage_2', '')))
            QMessageBox.information(parent, "Fichier chargé", f"Fichier chargé: {file_name}")

def save_configuration_action(parent):
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getSaveFileName(parent, "Enregistrer la configuration", "",
                                               "Tous les fichiers (*);;Fichiers texte (*.txt);;Fichiers CSV (*.csv)",
                                               options=options)
    if file_name:
        data = {
            'densite': float(parent.densite_input.text()),
            'porosite': float(parent.porosite_input.text()),
            'resistivite': float(parent.resistivite_input.text()),
            'epaisseur': float(parent.epaisseur_input.text()),
            'permeabilite': float(parent.permeabilite_input.text()),
            'plage_1': float(parent.plage1_input.text()),
            'plage_2': float(parent.plage2_input.text())
        }
        with open(file_name, 'w') as file:
            json.dump(data, file)
        QMessageBox.information(parent, "Fichier enregistré", f"Fichier enregistré: {file_name}")

def export_graph_png(parent):
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getSaveFileName(parent, "Exporter l'image", "",
                                                       "PNG Files (*.png);;Tous les fichiers (*)",
                                                       options=options)
    if file_name:
        parent.canvas.figure.savefig(file_name, format="png")
        QMessageBox.information(parent, "Image Exportée", f"L'image a été exportée sous {file_name}.png")
    else:
        QMessageBox.warning(parent, "Format non valide",
                                        "Veuillez choisir un fichier au format PNG ou JPEG.")

def export_graph_jpeg(parent):
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getSaveFileName(parent, "Exporter l'image", "",
                                                       "JPEG Files (*.jpg);;Tous les fichiers (*)",
                                                       options=options)
    if file_name:
            parent.canvas.figure.savefig(file_name, format="jpeg")
            QMessageBox.information(parent, "Image Exportée", f"L'image a été exportée sous {file_name}")
    else:
        QMessageBox.warning(parent, "Format non valide",
                                        "Veuillez choisir un fichier au format PNG ou JPEG.")

def export_csv(window):
    # Récupérer les données du graphique (x et y)
    try:
        ax = window.canvas.figure.gca()
        x_data = ax.lines[0].get_xdata()
        y_data = ax.lines[0].get_ydata()

        # Demander à l'utilisateur où sauvegarder le fichier CSV
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(window, "Exporter les résultats en CSV", "",
                                                   "CSV Files (*.csv);;All Files (*)", options=options)
        if file_path:
            # S'assurer que le fichier a l'extension .csv
            if not file_path.endswith('.csv'):
                file_path += '.csv'

            # Écriture des données dans le fichier CSV avec un séparateur correct
            with open(file_path, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file, delimiter=';')  # Utiliser ; comme séparateur pour compatibilité Excel
                writer.writerow(["Fréquence (Hz)", "Coefficient d'absorption"])
                writer.writerows(zip(x_data, y_data))

            QMessageBox.information(window, "Succès", "Les résultats ont été exportés avec succès.")
    except Exception as e:
        QMessageBox.warning(window, "Erreur", f"Une erreur est survenue lors de l'exportation : {str(e)}")
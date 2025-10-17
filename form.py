from PyQt5.QtWidgets import QMenuBar, QAction, QMessageBox

def create_menu_bar(parent, gestion_fichier):
    menu_bar = QMenuBar(parent)

    # Ajout du menu Fichier
    menu_fichier = menu_bar.addMenu("Fichier")

    # Action pour charger un fichier
    load_action = QAction("Charger un fichier", parent)
    load_action.triggered.connect(lambda: gestion_fichier.load_file(parent))
    menu_fichier.addAction(load_action)

    # Action pour sauvegarder la configuration
    save_action = QAction("Enregistrer la configuration", parent)
    save_action.triggered.connect(lambda: gestion_fichier.save_configuration_action(parent))
    menu_fichier.addAction(save_action)

    # Actions pour exporter le graphique
    export_graph = QAction("Exporter le graphique en PNG", parent)
    export_graph.triggered.connect(lambda: gestion_fichier.export_graph_png(parent))
    menu_fichier.addAction(export_graph)

    export_graph = QAction("Exporter le graphique en JPEG", parent)
    export_graph.triggered.connect(lambda: gestion_fichier.export_graph_jpeg(parent))
    menu_fichier.addAction(export_graph)

    # Action pour exporter les résultats en CSV
    export_csv_action = QAction("Exporter vers Fichier .csv", parent)
    export_csv_action.triggered.connect(lambda: gestion_fichier.export_csv(parent))
    menu_fichier.addAction(export_csv_action)

    # Ajout du menu Aide
    menu_aide = menu_bar.addMenu("Aide")

    # Action pour afficher des informations
    help_action = QAction("À propos", parent)
    help_action.triggered.connect(lambda: gestion_fichier.show_documentation(parent))
    menu_aide.addAction(help_action)

    return menu_bar

def reset_fields(window):
    window.densite_input.clear()
    window.porosite_input.clear()
    window.resistivite_input.clear()
    window.epaisseur_input.clear()
    window.permeabilite_input.clear()
    window.plage1_input.clear()
    window.plage2_input.clear()
    window.clear_plot()




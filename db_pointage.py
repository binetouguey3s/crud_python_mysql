import mysql.connector # Importation du module mysql.connector pour connecter à la BD MySQL

def get_connection(): # Fonction établir une connexion à la BD MySQL
    try:
        conn = mysql.connector.connect( 
            host="localhost",
            user="crud_user",
            password="Crud@1234!", 
            database="pointage_apprenant" 
        )
        print("Connexion MySQL réussie") #Messadge de succès de connexion
        return conn
    except mysql.connector.Error as err: #Gestion des erreurs de connexion
        print("Erreur de connexion MySQL :", err) # message d'erreur de connexion
        return None # Retourne None si la connexion échoue

get_connection() # Appel de la fonction


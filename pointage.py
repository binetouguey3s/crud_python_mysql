# Fichier principal pour gérer le pointage des apprenants
from db_pointage import get_connection 
def ajouter_apprenant(nom, prenom, id_apprenant, presence):
    conn = get_connection() 
    if conn:
        cursor = conn.cursor() 
        sql = "INSERT INTO Apprenants (nom, prenom, id_apprenant, presence) VALUES (%s,%s,%s,%s)" 
        cursor.execute(sql, (nom, prenom, id_apprenant, presence)) 
        conn.commit() 
        print("Apprenant ajouté avec succès") 
        conn.close()

def afficher_apprenants():
    conn = get_connection() 
    if conn:
        cursor = conn.cursor() 
        cursor.execute("SELECT * FROM Apprenants") 
        apprenants = cursor.fetchall() 
        for a in apprenants: 
            print(a) 
        conn.close()

def modifier_presence(id_apprenant, presence):
    conn = get_connection() 
    if conn:
        cursor = conn.cursor() 
        cursor.execute("UPDATE Apprenants SET presence=%s WHERE id_apprenant=%s", (presence, id_apprenant)) 
        conn.commit() 
        print("Présence modifiée avec succès") 
        conn.close()

def supprimer_apprenant(id_apprenant):
    conn = get_connection() 
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Apprenants WHERE id_apprenant=%s", (id_apprenant,))
        conn.commit()
        print("Apprenant supprimé avec succès")
        conn.close()
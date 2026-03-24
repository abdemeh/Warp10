# Telemetrie Cloud Server - Warp 10

Ce projet genere des series temporelles (GTS) pour une infrastructure de serveurs cloud, et utilise le moteur Warp 10 pour effectuer des calculs statistiques dynamiques (Moyenne, Mediane, Quartiles, Percentiles) via le langage natif WarpScript.

## 1. Architecture Cloud Spatiale

Au lieu d'associer les donnees par un simple Nom, Warp 10 utilise des Labels pour grouper chaque metrique. Nous utilisons la hierarchie suivante :
Region > Datacenter > Rack > Serveur

```mermaid
graph TD
    A[Region: EU] --> B[Datacenter: Paris-1]
    A --> C[Datacenter: Frankfurt-1]
    A --> D[Datacenter: Madrid-1]
    
    B --> E[Rack: Web-Rack-01]
    C --> E
    D --> E

    E --> F[Server: Node-A]

    F --> H("server.cpu.load (Numerique Double)")
    F --> I("server.ram.usage (Numerique LongMB)")
    F --> J("server.network.latency (Numerique Double ms)")
    F --> K("server.status (Booleen T/F)")
    F --> L("server.cooling.mode (Textuel String)")
    F --> M("server.engineer.location (Coordonnees GPS Lat/Lon)")
```

## 2. Deploiement Warp 10 Base de Donnees

Le projet necessite que la base Warp 10 soit lancee sur le port 8080.

```bash
docker start warp10
```

(Commande optionnelle pour creer le conteneur si manquant : `docker run -d -p 8080:8080 --name warp10 warp10io/warp10:3.5.0-ubuntu`)

## 3. Injection Massives des Metriques

Le script Python est concu pour creer 6 types de donnees differentes et les envoyer sur Warp 10.

```bash
source .venv/bin/activate
python main.py
```

## 4. Exploitation dans WarpStudio (Graphiques et Calculs)

1. Allez sur l'interface web **[WarpStudio](https://studio.senx.io/)**.
2. Renseignez l'Endpoint pour pointer vers votre base : `http://127.0.0.1:8080/api/v0/exec`.
3. Copiez tout le contenu de `script_wrap.txt` dans l'editeur et cliquez sur Execute.

### Apercu des resultats

- **Calculs et Statistiques (JSON / Logs)**
  ![Raw JSON](screenshots/rawjson.png)

- **Tableau de Bord / Graphes (DataViz)**
  ![DataViz](screenshots/dataviz.png)

- **Carte Europe - Region EU (3 datacenters)**
  ![Map Europe](screenshots/map_europe.png)

- **Carte Paris - Datacenter Paris-1 (ingenieur localisation GPS)**
  ![Map Paris](screenshots/map_paris.png)

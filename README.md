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

    B --> E[Rack: Rack-FR-01]
    C --> F[Rack: Rack-DE-01]
    D --> G[Rack: Rack-ES-01]

    E --> H[Server: Node-FR-A]
    F --> I[Server: Node-DE-A]
    G --> J[Server: Node-ES-A]

    H --> K("server.cpu.load (Double)")
    H --> L("server.ram.usage (Long MB)")
    H --> M("server.network.latency (Double ms)")
    H --> N("server.status (Boolean T/F)")
    H --> O("server.cooling.mode (String)")
    H --> P("server.engineer.location (Lat/Lon)")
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

- **Carte Europe - Region EU**
  ![Map Europe](screenshots/map_europe.png)

- **Carte Paris - Datacenter Paris-1**
  ![Map Paris](screenshots/map_paris.png)

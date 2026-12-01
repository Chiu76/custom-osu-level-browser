
# Introduction

Custom level browser for the game osu! with advanced filtering and grouping functionalities. This is an attempt to make it more manageable and fun to interact with the game's enormous amount of content.

# Current features
  
## 1. Data import: all ranked api data / local stable data
Imports global osu!api data of all ranked beatmaps, all beatmap packs, all user scores. This data needs to be downloaded, except for the user scores which are imported by the application (initial score import can take a few hours, subsequent imports only a few minutes).

The app can also import beatmaps, scores, and collections from a local osu!stable install.

## 2. Filter and sort beatmaps by your scores set on them 
### Example: acc>94, grade=S
Each beatmap has its "top score" attached in order to query against it, and users can choose criteria for which score gets attached (best accuracy, latest score, more options later).

Show only beatmaps with scores, or only without scores.
  
## 3. Filter and sort beatmaps by star ratings for aim / tapping / reading 
### Example: sr_aim>4, sr_tap=1.2-2.5, sr_read<1
Can explicitly view and interact with star rating sub-values for aim, tapping/speed, reading.

## 4. Groupings set operations
**Perform set operations between groupings** (collections, packs, bpm, ranked year, ranked month, artist first letter, title first letter, ar, od, cs).

1. Show the **intersection between selected sources and groupings**:
>right click one or more groupings to select as "Source"

>left click one or more different groupings to select as "Grouping"

2. **Select more than one source/grouping of a type to see their union** (example: select two different collections as active groupings, and it will show the beatmaps from either of these two collections).


## 5. Groupings selected counts
See the count of beatmaps which would be selected out of the total for a grouping by enabling the selected counts feature.

## 6. Use all above features at the same time

**Example 1**: select your favorite year as Source, add a filter by: tap_sr=2.4-2.9, switch the grouping type to BPM and enable groupings selected counts: explore the levels of that year within a specific tapping difficulty range, and quickly swap out which BPM the maps you are looking for should be.

**Example 2**: only show beatmaps with scores, add a filter for: acc<100, sort them by tapping star rating: this shows all the beatmaps that you played and don't have a SS on in order of their tapping difficulty.

Explore the game's contents however you wish using all of these options.

# Setup

Requires uv and git to be installed on your system.

**Under directory backend/:**
1. create .env file by making a copy of .env.example and renaming it to .env
2. add path to osu!stable instance under OSU_DIRECTORY in .env (this is only required for the osu!stable import functionality)
3. download the latest "osu_api_db_cache.sqlite" file (https://mega.nz/file/YM1QmaKI#JUfyjPnkcmnG0eppHrWJ1cNj5e9IfvqKr2DVgVcbFgA) and add its path under OSU_API_DATA_CACHE_DB_PATH in .env
4. add your osu! user id under USER_ID in .env
5. add your cliend id and client secret under CLIENT_ID, CLIENT_SECRET in .env (read here on how to obtain them: https://osu.ppy.sh/docs/index.html#managing-oauth-applications)
6. see commands below to import the data and run the application

# Commands

Open a terminal from the directory backend/ to run the following commands. Make sure you read the Setup section above before running any commands.

1. **Initial sync command**:
>uv sync

2. **Import osu!api data from local "osu_api_data_cache.sqlite" db file**:
>uv run api_import

3. **Import osu!stable data** (optional) :
>uv run stable_import

4. **Download every score the user has ever set / latest scores since the previous execution** (optional):
Initial score import can take a few hours, subsequent imports only take a few minutes. You can use the app while scores are downloading. **Note you need to run the api_import again to add the new scores to the app**.

>uv run oadc_update

>uv run api_import

5. **Run the application**:
>uv run fastapi run

Access the app in the browser at: http://localhost:8000/

# Planned features

- generate the whole osu!api db within the app instead of downloading it separately (initial download will still be advised and the app will only pull the latest beatmaps / packs / star ratings / etc)
- better UI
- import data directly from a local Lazer instance
- custom tapping difficulty measures based on time between triples/bursts/streams
## Introduction

Custom level browser for the game osu! with advanced filtering and grouping functionalities. It is an attempt to make it more manageable and fun to interact with the game's enormous amount of content.

## Current features

Parses global osu!api data of all ranked beatmaps, all beatmap packs, all user scores. This data needs to be downloaded, except for the user scores which are imported by the application (initial score import can take a few hours, subsequent imports only a few minutes).

The app can also import beatmaps, scores, and collections from a local osu!stable install.

#### Shows star rating sub-values for aim, speed (tapping), reading. Can sort and filter by these sub-values, for example: sr_tap=1.2-2.5, sr_aim>4, sr_read<1.

Filter and sort beatmaps by their scores (example: acc>94, grade=S). Each beatmap has its "top score" attached in order to query against it, and users can choose criteria for which score gets attached (best accuracy, latest score, more options later).

Perform set operations between groupings (collections, packs, bpm, ranked year, ranked month, artist first letter, ar, od, cs): 
1. right click a grouping to select it as "Source"
2. left click a different grouping to select it as a "Grouping"
3. this leads to showing only the intersection of the two groupings

Multiple selected sources and groupings are supported per grouping type.

## Setup

Requires uv and git to be installed on your system.

Under directory backend/: 
1. create .env file by making a copy of .env.example and renaming it to .env
2. add path to osu!stable instance under OSU_DIRECTORY in .env (this is only required for the osu!stable import functionality)
3. download the latest "osu_api_db_cache.sqlite" file (https://mega.nz/file/YM1QmaKI#JUfyjPnkcmnG0eppHrWJ1cNj5e9IfvqKr2DVgVcbFgA) and add its path under OSU_API_DATA_CACHE_DB_PATH in .env
4. add your osu! user id under USER_ID in .env
5. add your cliend id and client secret under CLIENT_ID, CLIENT_SECRET in .env (read here on how to obtain them: https://osu.ppy.sh/docs/index.html#managing-oauth-applications)
6. see commands below to import the data and run the application

## Commands
Open a terminal from the directory backend/ to run the following commands. Make sure you read the Setup section above before running any commands.

Initial sync command:
- uv sync

Import osu!api data from local "osu_api_data_cache.sqlite" db file:
- uv run api_import

Import osu!stable data:
- un run stable_import

Download every score the user has ever set / latest scores since the previous execution (initial score import can take a few hours, subsequent imports only take a few minutes). You can use the app while scores are downloading. Note you need to run the api_import again to add the new scores to the app.
- uv run oadc_update
- uv run api_import

Run the application:
- uv run fastapi run

Access the app in the browser at: http://localhost:8000/

## Planned features

- generate the whole osu!api db within the app instead of downloading it separately (initial download will still be advised and the app will only pull the latest beatmaps / packs / star ratings / etc)
- better UI
- import data directly from a local Lazer instance
- custom tapping difficulty measures based on time between triples/bursts/streams
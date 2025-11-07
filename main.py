import os
from datetime import timedelta
import sc2reader
import pandas as pd

def main():
    folder_path = 'rep/'
    for f in os.listdir(folder_path):
        file = os.path.join(folder_path, f)
        if os.path.isfile(file):
            print(f'file: {file}')
            try:
                do(file)
            except Exception as e:
                print("except")
                print(e)
            print('\n\n')

def do(replay_name):
    replay = sc2reader.load_replay(replay_name)

    print(f'map: {replay.map_name} {replay.release_string}')
    print(f'mode: {replay.real_type}')
    print(f'players count: {len(replay.players)}')
    print(f'players: {replay.players}')
    print(f'resume from replay: {replay.resume_from_replay}')

    upgrades = (pd.DataFrame([vars(item) for item in replay.tracker_events])
        .loc[lambda df: df['upgrade_type_name'].notna()]
        ['upgrade_type_name']
        .drop_duplicates()
        )

    game_modes = (upgrades
        .loc[lambda x: x.str.startswith('GameMode')]
        .tolist()
        )
    print(f'game modes: {game_modes}')

    mutations = (upgrades
        .loc[lambda x: x.str.startswith('Mutation')]
        .tolist()
        )
    print(f'mutations: {mutations}')

    races = {
        'WorkerSelect': 'select',
        'WorkerTerran': 'terran',
        'WorkerZerg': 'zerg',
        'WorkerProtoss': 'protoss',
        'WorkerAbathur': 'abathur',
        'WorkerAlarak': 'alarak',
        'WorkerArtanis': 'artanis',
        'WorkerDehaka': 'dehaka',
        'WorkerFenix': 'fenix',
        'WorkerHorner': 'hanhorner',
        'WorkerKarax': 'karax',
        'WorkerKerrigan': 'kerrigan',
        'WorkerMengsk': 'mengsk',
        'WorkerNova': 'nova',
        'WorkerRaynor': 'raynor',
        'WorkerStetmann': 'stetmann',
        'WorkerStukov': 'stukov',
        'WorkerSwann': 'swann',
        'WorkerTychus': 'tychus',
        'WorkerVorazun': 'vorazun',
        'WorkerZagara': 'zagara',
    }
    race = (pd.DataFrame([vars(item) for item in replay.tracker_events])
        .loc[lambda df: df["unit_type_name"].notna()]
        .loc[lambda x: x.unit_type_name.isin(races.keys())]
        .sort_values(by='frame', ascending=False)
        ["unit_type_name"]
        .map(races)
        .iloc[0]
        )
    print(f'race played: {race}')

    base_destroyed_loop = -1
    try:
        base_destroyed_loop = (pd.DataFrame([vars(item) for item in replay.tracker_events])
            .loc[lambda df: df['upgrade_type_name'].notna()]
            .loc[lambda x: x.upgrade_type_name == "PlayerStateVictory"]
            .iloc[0]
            ["frame"]
            )
    except:
        try:
            base_destroyed_loop = (pd.DataFrame([vars(item) for item in replay.tracker_events])
                .loc[lambda df: df['unit_type_name'].notna()]
                .loc[lambda x: x.unit_type_name == "DeathBurstProtoss"]
                .iloc[0]
                ["frame"]
                ) - 88
        except:
            pass

    print(f'base destroyed loop {base_destroyed_loop}')
    print(f'base destroyed time {loops_to_time(base_destroyed_loop)}')

def loops_to_time(loops):
    td = timedelta(seconds=loops/22.4)
    hours = td.seconds // 3600
    minutes = (td.seconds % 3600) // 60
    seconds = td.seconds % 60
    microseconds = td.microseconds
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{microseconds:06d}"



if __name__ == "__main__":
    print('0v1v3\n')
    main()

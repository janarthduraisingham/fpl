import pandas as pd
from pyprojroot import here
import seaborn as sns
import matplotlib.pyplot as plt
from fpl.player_data import initial_squad_tracker

def points_tracker(initial_pids, filename = "points_tracker_jd", cumulative=False, cutoff=38):
    points = pd.read_csv(here('data/'+filename+'.csv')).merge(
        initial_squad_tracker(initial_pids)[['GW', 'total_points']],
        left_on = "gw",
        right_on = "GW"
    ).rename(
        columns = {'total_points':'initial 15'}
    )

    if cumulative == True:
        points['me'] = points['me'].cumsum()
        points['average'] = points['average'].cumsum()
        points['initial 15'] = points['initial 15'].cumsum()

    # points = points[points['gw']<=gw].melt(
    #     id_vars = ['gw', 'GW'],
    #     var_name= 'team',
    #     value_name= 'points'
    # )

    points = points[points['gw']<=cutoff].melt(
            id_vars = ['gw', 'GW'],
            var_name= 'team',
            value_name= 'points'
        )

    sizes = {"me": 3,
             "average": 1,
             "initial 15":1}

    ax = sns.lineplot(data=points, x='gw', y='points', hue = 'team', size='team',
                      sizes = sizes)
    
    if cumulative == False:
        ax.set_ylim(0, 115)
    #else:
        #ax.set_ylim(0, 75*gw)

    plt.show()
    

if __name__ == '__main__':
    print(points_tracker(10))

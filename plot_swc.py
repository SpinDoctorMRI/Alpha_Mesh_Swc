import numpy as np
from src import Swc
import argparse
import matplotlib.pyplot as plt

def scatter_plot_swc(position_data,conn_data,type_data,ax):
    """Create a scatter plot from swc data.

    Args:
        position_data (np.ndarray): list of x,y,z positions
        conn_data (np.ndarray): list of connectivity information of nodes
        type_data (np.ndarray): list of types of nodes
        ax (optional,axis): axis object plot 
    """

    for c in conn_data:
        ax.plot(position_data[c,0],position_data[c,1],position_data[c,2])
    ax.scatter(position_data[:,0],position_data[:,1],position_data[:,2],c=type_data)
    

if __name__ == "__main__":

    description = """Reads a SWC file and visualize using matplotlib."""

    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Input SWC file.")
    args = parser.parse_args()


    figure = plt.figure()
    ax = figure.add_subplot(projection="3d")   
    swc = Swc(args.input,process=True,Delta=500,delta=400)

    p = swc.position_data
    t = swc.type_data
    c = swc.conn_data

    scatter_plot_swc(p,c,t,ax)
    plt.show()
   

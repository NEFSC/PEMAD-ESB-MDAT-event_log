# -*- coding: utf-8 -*-
#######################################################
# GPS_Files
# cycle through a directory, grab the GPS files exported
# from Echoview, cull/decimate the lines, and write to a new file
#
# jech
#######################################################

from pathlib import Path
from datetime import datetime, time, timedelta
import pandas as pd
import re

def DeltaSeconds(dtm):
    ''' calculate the delta times in seconds
        Input: date-time list
        Return: delta time
    '''
    dt = [(dtm[1]-dtm[0]).total_seconds()]
    for i in range(1,len(dtm)-1):
        dt.append((dtm[i+1]-dtm[i]).total_seconds())
    return dt

def create_dir(odir):
    ''' create a directory
        Input: directory name
        Return: True/False for success
    '''
    success = False
    if (odir.exists()):
        print('  Output Directory %s exists' % odir)
        success = True
    else:
        try:
            odir.mkdir()
        except OSError:
            print('  Unable to create directory %s' % odir)
            success = False
            exit()
        else:
            print('  Created output directory %s' % odir)
            success = True
    return success

topdir = Path('Y:/Shared drives/NMFS NEC PEMAD AA_Drix/DX202301/EK80_GPS_Files')

# create the output directory
outdir = topdir / 'resample_GPS'    
create_dir(outdir)

GPSfn = []
#for f in TopDirectory.glob('**/*.gps.csv'):
for f in topdir.glob('*_GPS.csv'):
    #print('GPS file: ', f)
    GPSfn.append(f)
    
# set the time interval in seconds
tint = '10s'
GPSdict = {}
for f in GPSfn:
    print("Doing: ", f)
    # create the outfile
    outfn = outdir / Path(str(f.stem)+'_resample.csv')
    outfile = open(outfn, 'w')
    outfile.write('date,time,lat_dd,lon_dd\n')

    # read the file
    with open(f, 'r') as infile:
        dlines = infile.readlines()

    # strip the header line
    dlines = dlines[1:]

    # lines to dictionary
    for line in dlines:
        #date, time, ms, lat, lon = ','.join([line.strip().split(",", maxsplit=6)[i] for i in [1,2,3,4,5]])
        date, time, ms, lat, lon = [line.strip().split(",", maxsplit=6)[i] for i in [1,2,3,4,5]]
        time = '.'.join([time, ms[0:3]])
        GPSdict[datetime.strptime('_'.join([date, time]), "%Y-%m-%d_%H:%M:%S.%3f")] = [lat, lon]

    # convert dictionary to panda dataframe
    df = pd.DataFrame.from_dict(GPSdict, orient='index')
    # set the index to date time
    df.index = pd.to_datetime(df.index)
    # resample to the time interval
    ivldata = df.resample(tint).first()
    ivldata = re.sub(r' +', ',', ivldata.to_string())
    ivldata = ivldata.splitlines()
    ivldata = [x for x in ivldata if x.split(',')[2] != 'NaN']
    for line in ivldata[1:]:
        outfile.write(line+'\n')
    outfile.close()

### end main

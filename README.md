# Acoustic Survey Metadata - Event Log
The event log is a file that hosts survey-level metadata for an acoustic survey. It contains dates, time, latitudes, longitudes, and event descriptors, e.g., where, why, what of activities during the survey. An event log can be created in different ways. Ideally, the event log is created while the survey is underway. In this case, the event log is populated as events occur, errors can be corrected in near real time, and the final audit can occur shortly after the survey. In other cases, the event log must be generated from scratch. This can be a much more time-intensive effort and should be avoided as much as possible.  
- [Create an Event Log](#Create-an-Event-Log)
- [Audit an Event Log](#Audit-an-Event-Log)

## Create an Event Log
### During a survey
TBD
### From Scratch
There can be a number of ways of creating an event log from scratch. Here we document creating the event log from global positioning system (GPS) data.
#### Derive from GPS Data
Depending on the survey, GPS data can be recorded by GPS receivers directly or from instruments that incorporate the data into the instruments' data stream. During active acoustic surveys, the echosounder EK80 records GPS data, typically at the rate of one reading per transmission (i.e., "ping"). These data are often extracted during normal data processing, so the "EK80 Data" section describes how to create the event log from EK80 data.
#### EK80 Data
The GPS data can be extracted from EK80 data using Echoview, Python, Matlab, or R software.
- Echoview
  - If Echoview is used as standard software to post-process active acoustic data, then it is a convenient way to extract GPS data. In our case, we use the scripting capability (using Python programs) of Echoview to extract GPS data from multiple files.
    - Create an EV file
      - Typically you would have created EV files as a normal step in your post-processing pipeline. If you haven't created on yet, you can open Echoview, add files, and save a temporary EV file.
    - Edit the Python program [EvCOM_ExportGPS.py](https://github.com/nmfs-ost/AA-SI_Echoview/blob/main/src/EvCOM_ExportGPS.py) to modify the parameter values
      - "svechogram" is the echogram variable from which to get the GPS data
      - "fnext" is the file name extension for the output file
      - "fnpre" is the file name prefix for the output file
      - "odname" is the output directory name. **It is hard coded to be a sub-folder/directory relative to the EV files!**
      - TBD - allow for different directory
    - Run the Python program [EvCOM_ExportGPS.py](https://github.com/nmfs-ost/AA-SI_Echoview/blob/main/src/EvCOM_ExportGPS.py) (you must have [EvCOM.py](https://github.com/nmfs-ost/AA-SI_Echoview/blob/main/src/EvCOM.py) available as it has the utility functions)
      - This program instantiates Echoview's COM scripting (you will see Echoview open), opens a dialog box to select EV files, and extracts the GPS data from the selected variable.
      - **You must have the scripting module licensed and available**
      - This program outputs comma-separated-variable (.csv) format files.
      - Be careful about selecting the GPS variable. The EK80 can record GPS data at the native GPS output, which can be 10s of Hz. Depending on your needs, selecting GPS at the transmission rate (i.e., ping rate) is usually sufficient.
    - Because the output is organized by EV files, you will need to concatenate the GPS files. This can be done many different ways, but here is some example code:
      ```python
      from pathlib import Path

      # input data directory
      ddir = Path('/home/user/GPS_data_directory')
      # output data file name with path
      outfn = ddir / Path('cat_file.csv')
      with outfn.open('a') as flw:
          sfls = sorted(ddir.glob('*.csv'))
          for f in sfls:
              print(f'Concatenating: {f}')
              flw.write(f.read_text())
      ```   
- Python
  - TBD
- Matlab
  - TBD
- R
  - TBD

#### Set Time Interval
After you have the full set of GPS data, you may want to cull the number of data points because the file is too large or you would like to specify a time interval. The Python program [Cull-GPS-Lines.py](https://github.com/jmjech/event_log/blob/main/src/Cull-GPS-Lines.py) is an example of an program that will select GPS data based on a time interval. It is hard coded for the Echoview GPS output and you need to modify the variable "tint" for your time interval.

## Audit an Event Log

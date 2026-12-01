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
The GPS data can be extracted from EK80 data using Python, Matlab, R, or Echoview software.
- Echoview
  - If Echoview is used as standard software to post-process active acoustic data, then it is a convenient way to extract GPS data. In our case, we use the scripting capability (using Python programs) of Echoview to extract GPS data from multiple files.
- Python
  - TBD
- Matlab
  - TBD
- R
  - TBD

## Audit an Event Log

# Acoustic Survey Metadata - Event Log
The event log is a file that hosts survey-level metadata for an acoustic survey. It contains the begin and end dates, times, latitudes, longitudes, and event descriptors, e.g., where, why, what of activities during the survey. Using the event log, one can find the beginning and ending time of an event, e.g., a transect, and use those to select other data that are time synchronized. For example, if you want the data along a specific transect, you can query the event log for the beginning and ending times for that transect and then select EK80 data that correspond to that transect. Depending on how you set up your event log, you may have a code for a transect or set of transects associated with a geographic feature or a structure, such as a wind turbine. In this case, you can use the event log to select data associated with that feature.  

An event log can be created in different ways. Ideally, the event log is created while the survey is underway. In this case, the event log is populated as events occur, errors can be corrected in near real time, and the final audit can occur shortly after the survey. In other cases, the event log must be generated from scratch. This can be a much more time-intensive effort and should be avoided as much as possible.  
- [Create an Event Log](#Create-an-Event-Log)
- [Integrate GIS Information](#Integrate-GIS-Data)
- [Final Event Log](#Final-Event-Log)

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
      - Typically you would have created EV files as a normal step in your post-processing pipeline. If you haven't created one, you can open Echoview, add files, and save a temporary EV file.
    - Edit the Python program [EvCOM_ExportGPS.py](https://github.com/nmfs-ost/AA-SI_Echoview/blob/main/src/EvCOM_ExportGPS.py) to modify the parameter values
      - "svechogram" is the echogram variable from which to get the GPS data
      - "fnext" is the file name extension for the output file
      - "fnpre" is the file name prefix for the output file
      - "odname" is the output directory name. **It is hard coded to be a sub-folder/directory relative to the EV files!**
      - TBD - allow for a different output directory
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
  - You can use Echopype to extract the GPS data. TBD
- Matlab
  - TBD
- R
  - TBD

#### Set Time Interval
After you have the full set of GPS data, you may want to cull the number of data points because the file can be quite large or you would like to specify a time interval. The Python program [Cull-GPS-Lines.py](https://github.com/jmjech/event_log/blob/main/src/Cull-GPS-Lines.py) is an example of an program that will select GPS data based on a time interval. It is hard coded for the Echoview GPS output and you need to modify the variable "tint" for your time interval.

#### Assign Events to GPS Data
Now comes the hard part - assigning events to the GPS data. This can be incredibly tedious when done by hand, so it is beneficial to develop an automated/semi-automated way to do this. There are probably many ways to do this by hand, but we have opened the GPS data file in [QGIS](https://www.qgis.org/) and laboriously selected GPS data points (i.e., lines in the GPS file) at the beginning and end of each event. After all events have been identified, the remaining lines can be deleted for the event-log file - i.e., it is best to copy the original GPS data file to a new file that is aptly named as the event log file. An example set of files exemplify this process:
- [echoview_output_GPS.csv](https://github.com/jmjech/event_log/blob/main/docs/echoview_output_GPS.csv) is a snippit (less than 1 minute) of an example file of GPS output from Echoview. In this case, the output is at 100 Hz.
- [echoview_output_GPS_resample.csv](https://github.com/jmjech/event_log/blob/main/docs/echoview_output_GPS_resample.csv) is a snippit of an example of a GPS output at 10-second intervals.
- [example_eventlog.csv](https://github.com/jmjech/event_log/blob/main/docs/example_eventlog.csv) is an example event log file from a survey in southern New England using the DriX 18 uncrewed surface vehicle (USV). This is the base event log file and is the culmination of assigning events to GPS data.

## Integrate GIS Data
The base event-log file can be used for a number of different purposes. The main function is that it provides synchronized date, time, GPS, and events. Using the GPS information, the event log can be merged with other geospatial data to provide more context and/or connections to other geospatial data.  

As an example, for surveys conducted by the NEFSC in offshore energy development areas, we integrated geospatial information collated by the Bureau of Ocean Energy Management (BOEM) (also known as the Marine Minerals Administration (MMA)). These include [marine cadastre](https://www.boem.gov/oil-gas-energy/mapping-and-data/marinecadastregov/marinecadastregov) data that can be used to identify geographic areas for the events. We use the BOEM GIS information as a standard reference to geographic areas and features associated with offshore energy development.

### Python Program to Merge GIS Data
We developed a [Python program](https://github.com/jmjech/event_log/blob/main/src/match_eventlog_to_shapefiles.py) to merge the base event-log file with other geospatial, e.g., GIS shapefiles, data. This program is hard coded for the BOEM shapefiles [BOEM Shapefiles](#BOEM-Shapefiles) below. Also note that some of the BOEM shapefiles were not readable by the Python package [GeoPandas](https://geopandas.org/) and we needed to import to QGIS and export to a new shapefile. 

### GIS Files
We typically use GIS shapefiles to visualize and merge spatial data. Shapefiles are a ubiquitous format that can be read by most any spatial software, such as ArcGIS, QGIS, Geopandas in Python, etc. There are a number of different ways to access and store GIS files, including local file storage, cloud storage (e.g., GCP, GitHub), and via URL (e.g., ArcGIS REST API). Here we provide information on our commonly used shapefiles.  

#### BOEM Shapefiles
BOEM is responsible for managing offshore energy leases in the United States and has developed a spatial planning scheme with associated shapefiles. The [marine cadastre](https://hub.marinecadastre.gov/) website provides access to the spatial data for offshore wind areas in the U.S.  

To get a URL for accessing data via a RESTful API:  

**Sometimes the URL has a trailing "0". It seems you must remove this from the URL for it to work**  

**Clicking directly on the "...URL" link will take you to the API site. If you want to copy the URL, right click on the link and copy the link address. You can then use this link in your GIS software**  

- Click on "National Viewer" in the Marine Cadastre site. I click "cancel" to log in.
- From there, you will be routed to [NOAA's ArcGIS maps site](noaa.maps.arcgis.com/apps/mapviewer/index.html?webmap=1d2ed214322c4130a034c691a9c462b0).
- Click on the "layers" icon on the left <img src="images/layer_icon.png" width="25" height="25">. Under "Ocean Uses" are:
  - Offshore Wind Turbines
    - Click on "Offshore Wind Turbines"
    - On the right click on "Information"
    - Under "Source Layer", click on "Offshore Wind Turbines"
    - In the URL text box, click on the copy icon <img src="images/URL_icon.png" width="25" height="25"> to get the URL.
    - You can use the URL in QGIS to add a layer.
    - [Offshore Wind Turbines URL](https://coast.noaa.gov/arcgis/rest/services/Hosted/OffshoreWindTurbines/FeatureServer/0)
 - Offshore Wind Energy Lease Outlines
   - Click on "Offshore Wind Energy Lease Outlines"
   - follow the steps outlined in offshore wind turbines to get the URL for the lease outlines.
   - [Offshore Wind Energy Lease Outlines URL](https://services7.arcgis.com/G5Ma95RzqJRPKsWL/arcgis/rest/services/Wind_Lease_Boundaries__BOEM_/FeatureServer/8)
- Under "Boundaries" are:
 - Protractions: "OCS Protraction Polygons - 1st Division"
   - follow the steps outlined for offshore wind turbines to get the URL for the protractions
   - [Protractions URL](https://services7.arcgis.com/G5Ma95RzqJRPKsWL/arcgis/rest/services/OCS_Protraction_Polygons___1st_Division/FeatureServer/11)
 - Blocks: "OCS Block Polygons - 2nd Division"
   - follow the steps outlined for offshore to get the URL for the blocks
   - [Blocks URL](https://services7.arcgis.com/G5Ma95RzqJRPKsWL/arcgis/rest/services/OCS_Block_Polygons___2nd_Division/FeatureServer/7)
 - Aliquots: It does not appear the aliquots can obtained here. See the download section to get the aliquot data.

To download data:
- Navigate to the main [marine cadastre](https://hub.marinecadastre.gov/) site. 
- Click on "All Content" just below the "Search Content" field
- You can filter by "Bureau of Ocean Energy Management (BOEM) (13)" and "Bureau of Ocean Energy Management (1)" to find:
  - "OCS Protraction Polygons - 1st Division"
    - click on the highlighted text and
    - on the left will be a "Download" button.
    - [download URL](https://hub.marinecadastre.gov/datasets/db04973405494cf18acb3135ab6b3326/explore?location=0.596015%2C0.000000%2C1.00)
  - "OCS Block Polygons - 2nd Division"
    - click on the highlighted text and
    - on the left will be a "Download" button.
    - [download URL](https://hub.marinecadastre.gov/datasets/06f9eddec8a44de7aa79869b5ebc62eb/explore?location=0.596015%2C0.000000%2C1.00)
  - "OCS Aliquot 16th Polygons - 3rd Division"
    - click on the highlighted text and
    - on the left will be a "Download" button.
    - [download URL](https://hub.marinecadastre.gov/datasets/1bea5e2e6b184e37846a0bd6eba6dd47/explore?location=15.475291%2C-10.297203%2C1)
  - "Offshore Wind Lease Outlines"
    - click on the highlighted text and
    - on the left will be a "Download" button.
    - [download URL](https://hub.marinecadastre.gov/datasets/709831444a234968966667d84bcc0357/explore?location=36.184711%2C-96.692134%2C4)
- For the offshore wind turbine locations, you can filter by "NOAA GeoPlatforms" or search for "Offshore Wind Turbines"
  - click on the highlighted text and
  - on the left will be a "Download" button.
  - [download URL](https://hub.marinecadastre.gov/datasets/f39813f704d04702a7035492fba6e9ca/explore?location=39.000000%2C-73.250000%2C7)

#### MA and RI State Waters
The BOEM cadastre only accounts for Federal waters, i.e., beyond 12 nmi from shore, so we needed shapefiles for Massachusetts and Rhode Island waters.
- Massachusetts State Waters
  - We used the [Massachusetts Ocean Sanctuaries](https://www.arcgis.com/home/item.html?id=38564bf4d7314f37964b9d41be658e30#overview) as a proxy for state waters
  - [MA State Waters URL](https://services1.arcgis.com/7iJyYTjCtKsZS1LR/arcgis/rest/services/Massachusetts_Ocean_Sanctuaries/FeatureServer)
- Rhode Island State Waters
  - We used the [Rhode Island Water Use Categories](https://www.rigis.org/datasets/edc::water-use-categories/about) as a proxy for state waters
  - [RI State Waters URL](https://services2.arcgis.com/S8zZg9pg23JUEexQ/arcgis/rest/services/HYDRO_Water_Use_Categories/FeatureServer/0/query?outFields=*&where=1%3D1)


**Special Considerations**
The Python package [GeoPandas](https://geopandas.org/) had difficulty reading the "OCS Block Polygons - 2nd Division" and "OCS Aliquot 16th Polygons - 3rd Division" shapefiles downloaded directly from BOEM. We needed to import them into QGIS and then export to new shapefiles. In this case, we filtered the data (using the "Query Builder" in the "Source" tab of the properties) so that the new shapefiles had only the polygons in southern New England and New England. This greatly reduced the size of the aliquot file.   

## Final Event Log
As an example, after integrating GIS data, we have a final event log
- [DX202301_eventlog_BOEM.csv](https://github.com/jmjech/event_log/blob/main/docs/DX202301_eventlog_BOEM.csv) is the final event log file from a survey of offshore energy areas using a DriX USV which includes merging events with BOEM spatial GIS shapefiles.



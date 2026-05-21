
import pandas as pd
import cbsodata

# Load neighborhood table 
data = pd.DataFrame(cbsodata.get_data('83765NED'))

print(data.columns.tolist())

# Get metadata first
meta = cbsodata.get_meta('85146NED',"DataProperties")

print(meta.keys())
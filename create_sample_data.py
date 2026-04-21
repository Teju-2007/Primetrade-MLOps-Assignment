import pandas as pd
import numpy as np

# Create 100 rows of fake price data 
data = {
    'close': np.random.uniform(50000,60000,100).tolist()
}
df = pd.DataFrame(data)
df.to_csv('data.csv',index=False)
print("Sample data.csv created!")
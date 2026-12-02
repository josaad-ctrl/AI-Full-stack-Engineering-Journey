from data_processing_and_analytics.pandas_dataframes.main import records,explore
def test_dimensions():
    r=explore(records()); assert r["series_shape"]==(3,); assert r["frame_shape"]==(3,1)
def test_mean(): assert explore(records())["chemistry_mean"]==205/3

from data_processing_and_analytics.data_selection.main import records,by_label,by_position
def test_selection():
    a=by_label(records()); b=by_position(records()); assert a.equals(b); assert a.shape==(2,2)
def test_scalar(): assert records().loc["A03","chemistry"]==48

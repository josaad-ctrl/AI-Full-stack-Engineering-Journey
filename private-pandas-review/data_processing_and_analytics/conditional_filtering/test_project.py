from data_processing_and_analytics.conditional_filtering.main import records,high_performers,needs_support,correct_score
def test_and(): assert high_performers(records()).index.tolist()==["A02"]
def test_or(): assert needs_support(records()).index.tolist()==["A03"]
def test_update():
    df=records(); updated=correct_score(df,"A03",58); assert updated.shape==df.shape; assert updated.loc["A03","chemistry"]==58; assert df.loc["A03","chemistry"]==48

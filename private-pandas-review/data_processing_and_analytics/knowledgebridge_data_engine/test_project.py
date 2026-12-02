from data_processing_and_analytics.knowledgebridge_data_engine.main import records,report
def test_report():
    r=report(records()); assert r=={"student_count":3,"subject_averages":{"chemistry":68.33,"mathematics":73.33},"high_performers":["A02"],"support_candidates":["A03"]}

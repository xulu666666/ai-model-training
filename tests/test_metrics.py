from ocr_cpu_lab.metrics.text import cer,exact_match
def test_metrics():
 assert cer(["cat"],["cat"])==0
 assert exact_match(["cat","dog"],["cat","dig"])==.5

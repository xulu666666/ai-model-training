from ocr_cpu_lab.data.charset import Charset
def test_ctc_decode():
 c=Charset("AB1")
 assert c.decode([1,1,0,2,3,3])=="AB1"
 assert c.encode("AB1")==[1,2,3]

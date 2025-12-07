# auto generated file
from doudian.core.DoudianOpApiRequest import DoudianOpApiRequest
from doudian.api.material_get_cap_info.param.MaterialGetCapInfoParam import MaterialGetCapInfoParam


class MaterialGetCapInfoRequest(DoudianOpApiRequest):

	def __init__(self):
		DoudianOpApiRequest.__init__(self)
		self.params = MaterialGetCapInfoParam()

	def getUrlPath(self, ):
		return "/material/get_cap_info"

	def getParams(self, ):
		return self.params




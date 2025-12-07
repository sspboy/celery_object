# auto generated file
from doudian.core.DoudianOpApiRequest import DoudianOpApiRequest
from doudian.api.brand_list.param.BrandListParam import BrandListParam


class BrandListRequest(DoudianOpApiRequest):

	def __init__(self):
		DoudianOpApiRequest.__init__(self)
		self.params = BrandListParam()

	def getUrlPath(self, ):
		return "/brand/list"

	def getParams(self, ):
		return self.params




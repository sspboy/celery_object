# auto generated file
from doudian.core.DoudianOpApiRequest import DoudianOpApiRequest
from doudian.api.product_setOnline.param.ProductSetOnlineParam import ProductSetOnlineParam


class ProductSetOnlineRequest(DoudianOpApiRequest):

	def __init__(self):
		DoudianOpApiRequest.__init__(self)
		self.params = ProductSetOnlineParam()

	def getUrlPath(self, ):
		return "/product/setOnline"

	def getParams(self, ):
		return self.params




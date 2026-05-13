from typing import Optional

from pydantic import BaseModel


class ProductRequest(BaseModel):
    """产品分析请求"""
    message: str
    image_url: Optional[str] = None
    thread_id: str
    target_market: Optional[str] = "欧美"  # 目标市场：欧美/东南亚/日韩/中东/拉美

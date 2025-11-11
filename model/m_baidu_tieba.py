# Disclaimer: This code is for learning and research purposes only. Users must comply with the following principles:
# 1. Not for any commercial use.
# 2. Must comply with the target platform's terms of use and robots.txt rules when using.
# 3. Must not perform large-scale crawling or cause operational disruption to the platform.
# 4. Must reasonably control request frequency to avoid unnecessary burden on the target platform.
# 5. Must not be used for any illegal or improper purposes.
#
# For detailed license terms, please refer to the LICENSE file in the project root directory.
# Using this code indicates that you agree to comply with the above principles and all terms in the LICENSE.


# -*- coding: utf-8 -*-
from typing import Optional

from pydantic import BaseModel, Field


class TiebaNote(BaseModel):
    """
    Baidu Tieba post
    """
    note_id: str = Field(..., description="Post ID")
    title: str = Field(..., description="Post title")
    desc: str = Field(default="", description="Post description")
    note_url: str = Field(..., description="Post link")
    publish_time: str = Field(default="", description="Publish time")
    user_link: str = Field(default="", description="User homepage link")
    user_nickname: str = Field(default="", description="User nickname")
    user_avatar: str = Field(default="", description="User avatar address")
    tieba_name: str = Field(..., description="Tieba name")
    tieba_link: str = Field(..., description="Tieba link")
    total_replay_num: int = Field(default=0, description="Total reply count")
    total_replay_page: int = Field(default=0, description="Total reply pages")
    ip_location: Optional[str] = Field(default="", description="IP geographic location")
    source_keyword: str = Field(default="", description="Source keyword")


class TiebaComment(BaseModel):
    """
    Baidu Tieba comment
    """

    comment_id: str = Field(..., description="Comment ID")
    parent_comment_id: str = Field(default="", description="Parent comment ID")
    content: str = Field(..., description="Comment content")
    user_link: str = Field(default="", description="User homepage link")
    user_nickname: str = Field(default="", description="User nickname")
    user_avatar: str = Field(default="", description="User avatar address")
    publish_time: str = Field(default="", description="Publish time")
    ip_location: Optional[str] = Field(default="", description="IP geographic location")
    sub_comment_count: int = Field(default=0, description="Sub-comment count")
    note_id: str = Field(..., description="Post ID")
    note_url: str = Field(..., description="Post link")
    tieba_id: str = Field(..., description="Tieba ID")
    tieba_name: str = Field(..., description="Tieba name")
    tieba_link: str = Field(..., description="Tieba link")


class TiebaCreator(BaseModel):
    """
    Baidu Tieba creator
    """
    user_id: str = Field(..., description="User ID")
    user_name: str = Field(..., description="Username")
    nickname: str = Field(..., description="User nickname")
    gender: str = Field(default="", description="User gender")
    avatar: str = Field(..., description="User avatar address")
    ip_location: Optional[str] = Field(default="", description="IP geographic location")
    follows: int = Field(default=0, description="Follow count")
    fans: int = Field(default=0, description="Fan count")
    registration_duration: str = Field(default="", description="Registration duration")

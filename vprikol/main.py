import datetime
import orjson
import aiohttp
from typing import List, Optional, Union, Literal, Dict, Any
from pydantic import TypeAdapter

from .models import (ServerStatusResponse, RatingResponse, CheckRpResponse, RpNickResponse, EstateResponse, MembersResponse,
                     FindPlayerResponse, OnlineResponse, TokenResponse, RequestLogResponse, RequestStatsResponse,
                     LeadersResponse, InterviewsResponse, PlayersResponse, MapResponse, RatingType, EstateType,
                     BotDetectionResponse, CheckRpManualOverridesListResponse, AIResponse, IdeasResponse,
                     SSSettings, SSValidateResponse,
                     PlayerNicknameResponse, NicknameHistoryEntry, MoneyHistoryEntry, EstateHistoryResponse, EstateHistoryType, AdminsResponse,
                     PlayerViewsResponse, PlayerSessionsResponse, PlayerCalendarResponse, ServerOnlineHistoryResponse,
                     EXPCalcResponse, MapZonesResponse, CurrencyResponse, PunishType, PunishHistoryResponse,
                     FindStatsResponse, TokensUsageResponse, RequestJournalKind, RequestJournalEntry, RequestJournalResponse, RequestsOverviewResponse,
                     PlayersRequest, GameEventRequest, PlayerExtendedEntry, IngameAdminData, IngameLeaderData,
                     IngameJudgeData, IngameMapData, IngameInterviewData, FractionSalariesRequest, IngameMemberEntry,
                     PunishRequest, CurrencyRequest, RankSalaryEntry, ItemsResponse, ItemsHistoryResponse,
                     AllServersStatusResponse, GhettoRatingResponse, GhettoCapturesResponse, FamilyTopResponse,
                     FamilyCapturesResponse, ShopsResponse, ItemMarketStatsResponse, MarketDealsResponse, RateLimitStatusResponse,
                     VoteType, PlayerVoteResponse, HiddenProfilesListResponse,
                     PlayerCommentCreateRequest, PlayerCommentDeleteRequest, PlayerCommentResponse,
                     PlayerCommentsListResponse, CommentComplaintCreateRequest, CommentComplaintResponse,
                     PendingCommentsResponse, PendingComplaintsResponse, AllCommentsResponse, CommentsCountResponse,
                     HostStatsResponse, FractionMemberHistoryResponse, FractionSalariesResponse, MarketplaceAuthorContext, MarketplaceAuthorRequest, MarketplaceListRequest,
                     MarketplaceContactClickRequest, MarketplaceFavoriteRequest, MarketplaceListingActionRequest, MarketplaceListingResponse,
                     MarketplaceListingDeleteRequest, MarketplaceListingsResponse, MarketplaceModerationListResponse, MarketplaceModerationRequest, MarketplaceMyListingsResponse,
                     MarketplacePromoteRequest, MarketplacePromoteResponse, MarketplaceSimilarResponse, MarketplaceUserListingCreateRequest,
                     MarketplaceUserListingPatchRequest)
from ._http import VprikolHTTPClient


TOKEN_LIST_ADAPTER = TypeAdapter(List[TokenResponse])
NICKNAME_HISTORY_ADAPTER = TypeAdapter(List[NicknameHistoryEntry])
MONEY_HISTORY_ADAPTER = TypeAdapter(List[MoneyHistoryEntry])
STR_LIST_ADAPTER = TypeAdapter(List[str])
CURRENCY_LIST_ADAPTER = TypeAdapter(List[CurrencyResponse])


class VprikolAPI(VprikolHTTPClient):
    def __init__(self, token: Optional[str] = None, base_url: str = "https://api.szx.su/",
                 timeout: Optional[Union[aiohttp.ClientTimeout, int, float]] = None, session: Optional[aiohttp.ClientSession] = None,
                 connector: Optional[aiohttp.BaseConnector] = None, retry_count: int = 0, retry_backoff: float = 0.25):
        self.headers = {"User-Agent": "vprikol-python-lib-7.4.7-release"}
        if token:
            self.headers["VP-API-Token"] = token
        super().__init__(base_url, self.headers, session=session, timeout=timeout, connector=connector,
                         retry_count=retry_count, retry_backoff=retry_backoff)

    async def get_token_info(self, token_id: Optional[int] = None) -> TokenResponse:
        params = {"token_id": str(token_id)} if token_id else None
        response = await self._request("GET", "token/info", params=params)
        return TokenResponse.model_validate(response)

    async def get_token_list(self, status: Optional[Literal["active", "deactivated"]] = None, ip_address: Optional[str] = None) -> List[TokenResponse]:
        params = {}
        if status:
            params["status"] = status
        if ip_address:
            params["ip_address"] = ip_address
        response = await self._request("GET", "token/list", params=params)
        return TOKEN_LIST_ADAPTER.validate_python(response)

    async def reissue_token(self, token_id: Optional[int] = None) -> TokenResponse:
        params = {"token_id": str(token_id)} if token_id else None
        response = await self._request("POST", "token/reissue", params=params)
        return TokenResponse.model_validate(response)

    async def update_token_settings(self, allowed_ips: Optional[List[str]] = None, token_id: Optional[int] = None) -> TokenResponse:
        params = {"token_id": str(token_id)} if token_id else None
        response = await self._request("PATCH", "token/settings", json_body={"allowed_ips": allowed_ips}, params=params)
        return TokenResponse.model_validate(response)

    async def get_token_limits(self, token_id: Optional[int] = None) -> RateLimitStatusResponse:
        params = {"token_id": str(token_id)} if token_id else None
        response = await self._request("GET", "token/limits", params=params)
        return RateLimitStatusResponse.model_validate(response)

    async def get_token_requests_history(self, token_id: Optional[int] = None, limit: int = 50,
                                         request_start_id: Optional[int] = None, date_from: Optional[datetime.datetime] = None,
                                         date_to: Optional[datetime.datetime] = None, api_method: Optional[str] = None,
                                         ip_address: Optional[str] = None) -> RequestLogResponse:
        params = {
            "limit": str(limit),
            "request_start_id": str(request_start_id) if request_start_id is not None else None,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None,
            "api_method": api_method,
            "ip_address": ip_address
        }
        if token_id is not None:
            params["token_id"] = str(token_id)
        response = await self._request("GET", "token/requests", params=params)
        return RequestLogResponse.model_validate(response)

    async def get_token_requests_stats(self, token_id: Optional[int] = None,
                                       date_from: Optional[datetime.datetime] = None, date_to: Optional[datetime.datetime] = None,
                                       api_method: Optional[str] = None, ip_address: Optional[str] = None) -> RequestStatsResponse:
        params = {
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None,
            "api_method": api_method,
            "ip_address": ip_address
        }
        if token_id is not None:
            params["token_id"] = str(token_id)
        response = await self._request("GET", "token/requests/stats", params=params)
        return RequestStatsResponse.model_validate(response)

    async def create_token(self, project_label: str, service: bool = False, disabled_logs: bool = False,
                           subscription_days: Optional[int] = None, allowed_ips: Optional[List[str]] = None,
                           bypass_antifloods: bool = False, allowed_methods: Optional[List[str]] = None,
                           rate_limits: Optional[Dict[str, Any]] = None, daily_limit: Optional[int] = None) -> TokenResponse:
        body = {"project_label": project_label, "service": service, "disabled_logs": disabled_logs,
                "subscription_days": subscription_days, "allowed_ips": allowed_ips,
                "bypass_antifloods": bypass_antifloods, "allowed_methods": allowed_methods,
                "rate_limits": rate_limits, "daily_limit": daily_limit}
        response = await self._request("POST", "token", json_body=body)
        return TokenResponse.model_validate(response)

    async def update_token(self, token_id: int, project_label: Optional[str] = None, activated: Optional[bool] = None,
                           service: Optional[bool] = None, disabled_logs: Optional[bool] = None,
                           add_subscription_days: Optional[int] = None, allowed_ips: Optional[List[str]] = None,
                           bypass_antifloods: Optional[bool] = None, allowed_methods: Optional[List[str]] = None,
                           rate_limits: Optional[Dict[str, Any]] = None, daily_limit: Optional[int] = None) -> TokenResponse:
        body = {}
        if project_label is not None:
            body["project_label"] = project_label
        if activated is not None:
            body["activated"] = activated
        if service is not None:
            body["service"] = service
        if disabled_logs is not None:
            body["disabled_logs"] = disabled_logs
        if add_subscription_days is not None:
            body["add_subscription_days"] = add_subscription_days
        if allowed_ips is not None:
            body["allowed_ips"] = allowed_ips
        if bypass_antifloods is not None:
            body["bypass_antifloods"] = bypass_antifloods
        if allowed_methods is not None:
            body["allowed_methods"] = allowed_methods
        if rate_limits is not None:
            body["rate_limits"] = rate_limits
        if daily_limit is not None:
            body["daily_limit"] = daily_limit
        response = await self._request("PUT", "token", params={"token_id": str(token_id)}, json_body=body)
        return TokenResponse.model_validate(response)

    async def delete_token(self, token_id: int) -> None:
        await self._request("DELETE", "token", params={"token_id": str(token_id)})

    async def update_fraction_record(self, server_id: int, fraction_id: int, online_players: int,
                                      leader_nickname: Optional[str] = None, modified_by: Optional[str] = 'admin') -> dict:
        body = {"server_id": server_id, "fraction_id": fraction_id, "online_players": online_players,
                "leader_nickname": leader_nickname, "modified_by": modified_by}
        return await self._request("PUT", "internal/fraction-record", json_body=body)

    async def get_available_methods(self) -> dict:
        return await self._request("GET", "internal/methods")

    async def get_server_status(self, server_id: Optional[int] = None) -> Union[ServerStatusResponse, AllServersStatusResponse]:
        params = {"server_id": str(server_id)} if server_id else None
        response = await self._request("GET", "status", params=params)
        if server_id is None:
            return AllServersStatusResponse.model_validate(response)
        return ServerStatusResponse.model_validate(response)

    async def get_rating(self, server_id: int, rating_type: RatingType) -> RatingResponse:
        params = {"server_id": str(server_id), "rating_type": rating_type.value}
        response = await self._request("GET", "rating", params=params)
        return RatingResponse.model_validate(response)

    async def get_estate(self, server_id: int, estate_type: Optional[EstateType] = None, nickname: Optional[str] = None,
                         min_id: Optional[int] = None, max_id: Optional[int] = None) -> EstateResponse:
        params = {
            "server_id": str(server_id),
            "type": estate_type.value if estate_type else None,
            "nickname": nickname,
            "min_id": str(min_id) if min_id is not None else None,
            "max_id": str(max_id) if max_id is not None else None
        }
        response = await self._request("GET", "estate", params=params)
        return EstateResponse.model_validate(response)

    async def check_rp_nickname(self, first_name: Optional[str] = None, last_name: Optional[str] = None) -> CheckRpResponse:
        params = {"first_name": first_name, "last_name": last_name}
        response = await self._request("GET", "checkrp", params=params)
        return CheckRpResponse.model_validate(response)

    async def generate_rp_nickname(self, gender: str, nation: str) -> RpNickResponse:
        params = {"gender": gender, "nation": nation}
        response = await self._request("GET", "rpnick", params=params)
        return RpNickResponse.model_validate(response)

    async def validate_ss_lines(self, lines: List[str]) -> SSValidateResponse:
        response = await self._request("POST", "ss/validate", json_body={"lines": lines})
        return SSValidateResponse.model_validate(response)

    async def generate_ss(self, screen: bytes, commands: List[str], settings: Optional[SSSettings] = None, *,
                          filename: str = "screen.png", extra: Optional[Dict[str, Any]] = None, **overrides: Any) -> bytes:
        settings = (settings or SSSettings()).model_copy(update=overrides) if overrides else (settings or SSSettings())

        form_data = aiohttp.FormData()
        form_data.add_field("screen", screen, filename=filename, content_type="image/png")
        for command in commands:
            form_data.add_field("commands", command)

        for name, value in (settings.to_api_kwargs() | (extra or {})).items():
            if value is None:
                continue
            if isinstance(value, bool):
                form_data.add_field(name, str(value).lower())
            elif isinstance(value, dict):
                form_data.add_field(name, orjson.dumps(value).decode())
            else:
                form_data.add_field(name, str(getattr(value, "value", value)))

        return await self._request("POST", "ss", data=form_data)

    async def generate_ai_situation(self, theme: str, executor_id: int, platform: str, *, nicknames: Optional[List[str]] = None,
                                    genre: Optional[str] = None, lines_count: Optional[int] = None,
                                    dialogue: Optional[bool] = None) -> AIResponse:
        payload = {"theme": theme, "executor_id": executor_id, "platform": platform, "nicknames": nicknames,
                   "genre": genre, "lines_count": lines_count, "dialogue": dialogue}
        response = await self._request("POST", "ai/situation", json_body={key: value for key, value in payload.items() if value is not None})
        return AIResponse.model_validate(response)

    async def generate_ai_ideas(self, executor_id: int, platform: str, *, place: Optional[str] = None,
                                organization: Optional[str] = None, mood: Optional[str] = None,
                                extra: Optional[str] = None) -> IdeasResponse:
        payload = {"executor_id": executor_id, "platform": platform, "place": place,
                   "organization": organization, "mood": mood, "extra": extra}
        response = await self._request("POST", "ai/ideas", json_body={key: value for key, value in payload.items() if value is not None})
        return IdeasResponse.model_validate(response)

    async def generate_text(self, prompt: str) -> str:
        response = await self._request("POST", "ai/text", json_body={"prompt": prompt})
        return response["text"]

    async def report_client_shop_snapshot(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._request("POST", "ingame/client/shops/report", json_body=payload)

    async def get_client_shop_snapshots(self, server_id: int, *, shop_id: Optional[int] = None, owner_nickname: Optional[str] = None,
                                        item_id: Optional[int] = None, type: Optional[Literal["buy", "sell"]] = None, min_price: Optional[int] = None,
                                        max_price: Optional[int] = None, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        params = {"server_id": server_id, "shop_id": shop_id, "owner_nickname": owner_nickname, "item_id": item_id, "type": type,
                  "min_price": min_price, "max_price": max_price, "limit": limit, "offset": offset}
        return await self._request("GET", "ingame/client/shops", params=params)

    async def get_leaders(self, server_id: int) -> LeadersResponse:
        response = await self._request("GET", "ingame/leaders", params={"server_id": str(server_id)})
        return LeadersResponse.model_validate(response)

    async def get_deputies(self, server_id: int) -> LeadersResponse:
        response = await self._request("GET", "ingame/deputies", params={"server_id": str(server_id)})
        return LeadersResponse.model_validate(response)

    async def get_interviews(self, server_id: int) -> InterviewsResponse:
        response = await self._request("GET", "ingame/interviews", params={"server_id": str(server_id)})
        return InterviewsResponse.model_validate(response)

    async def get_players(self, server_id: int) -> PlayersResponse:
        response = await self._request("GET", "ingame/players", params={"server_id": str(server_id)})
        return PlayersResponse.model_validate(response)

    async def get_server_map(self, server_id: int, only_ghetto: bool = False) -> MapResponse:
        params = {"server_id": str(server_id), "only_ghetto": str(only_ghetto).lower()}
        response = await self._request("GET", "ingame/map", params=params)
        return MapResponse.model_validate(response)

    async def find_player(self, server_id: int, nickname: Optional[str] = None, account_id: Optional[int] = None,
                          is_premium: bool = False, bypass_privacy: bool = False, executor_id: Optional[int] = None,
                          executor_site_id: Optional[int] = None,
                          platform: Optional[str] = None, is_incognito: bool = False) -> FindPlayerResponse:
        if not nickname and not account_id:
            raise ValueError("Необходимо указать nickname или account_id.")

        params = {
            "server_id": str(server_id),
            "is_premium": int(is_premium),
            "bypass_privacy": int(bypass_privacy),
            "is_incognito": int(is_incognito),
            "nickname": nickname,
            "account_id": str(account_id) if account_id is not None else None,
            "executor_id": str(executor_id) if executor_id is not None else None,
            "executor_site_id": str(executor_site_id) if executor_site_id is not None else None,
            "platform": platform
        }

        response = await self._request("GET", "player/find", params=params)
        return FindPlayerResponse.model_validate(response)

    async def vote_player(self, server_id: int, account_id: int, executor_id: int, platform: str,
                          vote: Optional[VoteType] = None) -> PlayerVoteResponse:
        body = {
            "server_id": server_id,
            "account_id": account_id,
            "executor_id": executor_id,
            "platform": platform,
            "vote": vote.value if vote is not None else None
        }
        response = await self._request("POST", "player/vote", json_body=body)
        return PlayerVoteResponse.model_validate(response)

    async def create_player_comment(self, data: PlayerCommentCreateRequest) -> PlayerCommentResponse:
        response = await self._request("POST", "player/comments", json_body=data.model_dump())
        return PlayerCommentResponse.model_validate(response)

    async def get_player_comments(self, server_id: int, account_id: int,
                                  executor_id: Optional[int] = None, platform: Optional[str] = None,
                                  limit: int = 20, offset: int = 0) -> PlayerCommentsListResponse:
        params = {"server_id": str(server_id), "account_id": str(account_id),
                  "limit": str(limit), "offset": str(offset)}
        if executor_id is not None:
            params["executor_id"] = str(executor_id)
        if platform is not None:
            params["platform"] = platform
        response = await self._request("GET", "player/comments", params=params)
        return PlayerCommentsListResponse.model_validate(response)

    async def get_my_player_comment(self, server_id: int, account_id: int,
                                    executor_id: int, platform: str) -> Optional[PlayerCommentResponse]:
        params = {"server_id": str(server_id), "account_id": str(account_id),
                  "executor_id": str(executor_id), "platform": platform}
        response = await self._request("GET", "player/comments/mine", params=params)
        if response is None:
            return None
        return PlayerCommentResponse.model_validate(response)

    async def delete_player_comment(self, data: PlayerCommentDeleteRequest) -> None:
        await self._request("DELETE", "player/comments", json_body=data.model_dump())

    async def get_player_comments_count(self, server_id: int, account_id: int) -> int:
        params = {"server_id": str(server_id), "account_id": str(account_id)}
        response = await self._request("GET", "player/comments/count", params=params)
        return CommentsCountResponse.model_validate(response).count

    async def create_comment_complaint(self, data: CommentComplaintCreateRequest) -> CommentComplaintResponse:
        response = await self._request("POST", "player/comments/complaint", json_body=data.model_dump())
        return CommentComplaintResponse.model_validate(response)

    async def get_pending_comments(self, limit: int = 20, offset: int = 0) -> PendingCommentsResponse:
        params = {"limit": str(limit), "offset": str(offset)}
        response = await self._request("GET", "player/comments/pending", params=params)
        return PendingCommentsResponse.model_validate(response)

    async def get_all_comments(self, limit: int = 20, offset: int = 0,
                               status: Optional[int] = None) -> AllCommentsResponse:
        params = {"limit": str(limit), "offset": str(offset)}
        if status is not None:
            params["status"] = str(status)
        response = await self._request("GET", "player/comments/all", params=params)
        return AllCommentsResponse.model_validate(response)

    async def moderate_comment(self, comment_id: int, action: str, moderator_id: int,
                               moderator_comment: Optional[str] = None) -> PlayerCommentResponse:
        body = {"action": action, "moderator_id": moderator_id, "moderator_comment": moderator_comment}
        response = await self._request("POST", f"player/comments/{comment_id}/moderate", json_body=body)
        return PlayerCommentResponse.model_validate(response)

    async def get_pending_complaints(self, limit: int = 20, offset: int = 0) -> PendingComplaintsResponse:
        params = {"limit": str(limit), "offset": str(offset)}
        response = await self._request("GET", "player/comments/complaints/pending", params=params)
        return PendingComplaintsResponse.model_validate(response)

    async def moderate_complaint(self, complaint_id: int, action: str, moderator_id: int) -> CommentComplaintResponse:
        body = {"action": action, "moderator_id": moderator_id}
        response = await self._request("POST", f"player/comments/complaints/{complaint_id}/moderate", json_body=body)
        return CommentComplaintResponse.model_validate(response)

    async def get_player_online(self, server_id: int, nickname: str, date_from: Optional[datetime.datetime] = None,
                                date_to: Optional[datetime.datetime] = None) -> OnlineResponse:
        params = {
            "server_id": str(server_id),
            "nickname": nickname,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None
        }
        response = await self._request("GET", "player/online", params=params)
        return OnlineResponse.model_validate(response)

    async def get_player_sessions(self, server_id: int, nickname: str,
                                  date_from: Optional[datetime.datetime] = None,
                                  date_to: Optional[datetime.datetime] = None,
                                  limit: int = 20, offset: int = 0) -> PlayerSessionsResponse:
        params = {
            "server_id": str(server_id),
            "nickname": nickname,
            "limit": str(limit),
            "offset": str(offset),
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None
        }
        response = await self._request("GET", "player/sessions", params=params)
        return PlayerSessionsResponse.model_validate(response)

    async def get_player_sessions_calendar(self, server_id: int, nickname: str, year: int, month: int) -> PlayerCalendarResponse:
        params = {"server_id": str(server_id), "nickname": nickname, "year": str(year), "month": str(month)}
        response = await self._request("GET", "player/sessions/calendar", params=params)
        return PlayerCalendarResponse.model_validate(response)

    async def get_player_nickname(self, server_id: int, account_id: int) -> PlayerNicknameResponse:
        params = {"server_id": str(server_id), "account_id": str(account_id)}
        response = await self._request("GET", "player/nickname", params=params)
        return PlayerNicknameResponse.model_validate(response)

    async def get_player_history(self, server_id: int, history_type: Literal['nickname', 'total_money'],
                                 nickname: Optional[str] = None, account_id: Optional[int] = None,
                                 date_from: Optional[datetime.datetime] = None,
                                 date_to: Optional[datetime.datetime] = None) -> Union[List[NicknameHistoryEntry], List[MoneyHistoryEntry]]:
        if not nickname and not account_id:
            raise ValueError("Необходимо указать nickname или account_id.")

        params = {
            "server_id": str(server_id),
            "type": history_type,
            "nickname": nickname,
            "account_id": str(account_id) if account_id is not None else None,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None
        }

        response = await self._request("GET", "player/history", params=params)
        if not response:
            return []
        if history_type == 'nickname':
            return NICKNAME_HISTORY_ADAPTER.validate_python(response)
        return MONEY_HISTORY_ADAPTER.validate_python(response)

    async def get_fraction_members(self, server_id: int, fraction_id: int) -> MembersResponse:
        params = {"server_id": str(server_id), "fraction_id": str(fraction_id)}
        response = await self._request("GET", "fraction/members", params=params)
        return MembersResponse.model_validate(response)

    async def get_fraction_salaries(self, server_id: int, fraction_id: int) -> FractionSalariesResponse:
        params = {"server_id": str(server_id), "fraction_id": str(fraction_id)}
        response = await self._request("GET", "fraction/salaries", params=params)
        return FractionSalariesResponse.model_validate(response)

    async def get_fraction_member_history(self, server_id: int, fraction_id: Optional[int] = None,
                                          nickname: Optional[str] = None,
                                          action: Optional[Literal['invite', 'fraction_change', 'rank_change', 'uninvite']] = None,
                                          date_from: Optional[datetime.datetime] = None,
                                          date_to: Optional[datetime.datetime] = None,
                                          limit: int = 50, offset: int = 0) -> FractionMemberHistoryResponse:
        params = {
            "server_id": str(server_id),
            "fraction_id": str(fraction_id) if fraction_id is not None else None,
            "nickname": nickname,
            "action": action,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None,
            "limit": str(limit),
            "offset": str(offset)
        }
        response = await self._request("GET", "fraction/member-history", params=params)
        return FractionMemberHistoryResponse.model_validate(response)

    async def get_admins_list(self, server_id: int) -> AdminsResponse:
        response = await self._request("GET", "admins/list", params={"server_id": str(server_id)})
        return AdminsResponse.model_validate(response)

    async def get_manual_checkrp_overrides(self) -> CheckRpManualOverridesListResponse:
        response = await self._request("GET", "internal/checkrp/overrides")
        return CheckRpManualOverridesListResponse.model_validate(response)

    async def confirm_rp_name(self, value_type: Literal["firstname", "surname"], value: str) -> None:
        params = {"type": value_type, "value": value}
        await self._request("POST", "internal/checkrp/confirm", params=params)

    async def deny_rp_name(self, value_type: Literal["firstname", "surname"], value: str) -> None:
        params = {"type": value_type, "value": value}
        await self._request("POST", "internal/checkrp/deny", params=params)

    async def reset_rp_name(self, value_type: Literal["firstname", "surname"], value: str) -> None:
        params = {"type": value_type, "value": value}
        await self._request("DELETE", "internal/checkrp/reset", params=params)

    async def get_current_ip(self) -> str:
        return await self._request("GET", "internal/ip")

    async def list_disabled_methods(self) -> List[str]:
        response = await self._request("GET", "internal/disabled-methods")
        return STR_LIST_ADAPTER.validate_python(response)

    async def disable_method(self, method_name: str) -> None:
        await self._request("POST", "internal/disabled-methods", params={"method_name": method_name})

    async def enable_method(self, method_name: str) -> None:
        await self._request("DELETE", "internal/disabled-methods", params={"method_name": method_name})

    async def detect_bots(self, server_id: int, date_from: Optional[datetime.datetime] = None,
                          date_to: Optional[datetime.datetime] = None) -> BotDetectionResponse:
        params = {
            "server_id": str(server_id),
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None
        }
        response = await self._request("GET", "internal/detect-bots", params=params)
        return BotDetectionResponse.model_validate(response)

    async def get_overall_requests_stats(self, date_from: Optional[datetime.datetime] = None,
                                         date_to: Optional[datetime.datetime] = None) -> RequestStatsResponse:
        params = {
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None
        }
        response = await self._request("GET", "internal/requests/stats", params=params)
        return RequestStatsResponse.model_validate(response)

    async def get_tokens_usage(self, date_from: datetime.date, date_to: Optional[datetime.date] = None) -> TokensUsageResponse:
        params = {"date_from": date_from.isoformat(), "date_to": date_to.isoformat() if date_to else None}
        response = await self._request("GET", "internal/requests/usage", params=params)
        return TokensUsageResponse.model_validate(response)

    async def get_requests_journal(self, kind: RequestJournalKind = "all", token_id: Optional[int] = None, api_method: Optional[str] = None,
                                   ip_address: Optional[str] = None, status_code: Optional[int] = None, date_from: Optional[datetime.datetime] = None,
                                   date_to: Optional[datetime.datetime] = None, before_id: Optional[int] = None, limit: int = 50) -> RequestJournalResponse:
        params = {"kind": kind, "token_id": str(token_id) if token_id is not None else None, "api_method": api_method, "ip_address": ip_address,
                  "status_code": str(status_code) if status_code is not None else None, "date_from": date_from.isoformat() if date_from else None,
                  "date_to": date_to.isoformat() if date_to else None, "before_id": str(before_id) if before_id is not None else None, "limit": str(limit)}
        response = await self._request("GET", "internal/requests/journal", params=params)
        return RequestJournalResponse.model_validate(response)

    async def get_requests_overview(self, hours: int = 24) -> RequestsOverviewResponse:
        response = await self._request("GET", "internal/requests/overview", params={"hours": str(hours)})
        return RequestsOverviewResponse.model_validate(response)

    async def get_request_by_id(self, request_id: str) -> RequestJournalEntry:
        response = await self._request("GET", f"internal/requests/by-id/{request_id}")
        return RequestJournalEntry.model_validate(response)

    async def get_estate_history(self, server_id: int, estate_type: EstateHistoryType, estate_id: int, limit: int = 15,
                                 offset: int = 0) -> EstateHistoryResponse:
        params = {"server_id": str(server_id), "estate_type": estate_type.value, "estate_id": str(estate_id),
                  "limit": str(limit), "offset": str(offset)}
        response = await self._request("GET", "estate/history", params=params)
        return EstateHistoryResponse.model_validate(response)

    async def get_player_views(self, server_id: int, nickname: str, limit: int = 5) -> PlayerViewsResponse:
        params = {"server_id": str(server_id), "nickname": nickname, "limit": str(limit)}
        response = await self._request("GET", "player/views", params=params)
        return PlayerViewsResponse.model_validate(response)

    async def hide_profile(self, platform: Literal['vk', 'tg', 'ds'], user_id: int, server_id: int, nickname: str,
                           is_superadmin: bool = False) -> None:
        body = {
            "platform": platform,
            "user_id": user_id,
            "server_id": server_id,
            "nickname": nickname,
            "is_superadmin": is_superadmin
        }
        await self._request("POST", "internal/privacy/hide", json_body=body)

    async def unhide_profile(self, platform: Literal['vk', 'tg', 'ds'], user_id: int, server_id: int, nickname: str,
                             is_superadmin: bool = False) -> None:
        body = {
            "platform": platform,
            "user_id": user_id,
            "server_id": server_id,
            "nickname": nickname,
            "is_superadmin": is_superadmin
        }
        await self._request("DELETE", "internal/privacy/unhide", json_body=body)

    async def get_hidden_players(self, user_id: int) -> HiddenProfilesListResponse:
        response = await self._request("GET", "internal/privacy/list",
                                       params={"user_id": str(user_id)})
        return HiddenProfilesListResponse.model_validate(response)

    async def clear_hidden_profiles(self, user_id: int) -> None:
        await self._request("DELETE", "internal/privacy/clear", json_body={"user_id": user_id})

    async def get_server_online_history(self, server_id: int, hours: int = 24) -> ServerOnlineHistoryResponse:
        params = {"server_id": str(server_id), "hours": str(hours)}
        response = await self._request("GET", "status/history", params=params)
        return ServerOnlineHistoryResponse.model_validate(response)

    async def calculate_exp(self, current_lvl: int, target_lvl: int, current_exp: int) -> EXPCalcResponse:
        params = {"current_lvl": str(current_lvl), "target_lvl": str(target_lvl), "current_exp": str(current_exp)}
        response = await self._request("GET", "exp_calc", params=params)
        return EXPCalcResponse.model_validate(response)

    async def get_map_zones(self, server_id: int) -> MapZonesResponse:
        response = await self._request("GET", "ingame/map/zones", params={"server_id": str(server_id)})
        return MapZonesResponse.model_validate(response)

    async def get_currency(self, server_id: int) -> CurrencyResponse:
        response = await self._request("GET", "ingame/currency", params={"server_id": str(server_id)})
        return CurrencyResponse.model_validate(response)

    async def get_all_currencies(self) -> List[CurrencyResponse]:
        response = await self._request("GET", "ingame/currency/all")
        return CURRENCY_LIST_ADAPTER.validate_python(response)

    async def get_punishes(self, server_id: int, player_nickname: Optional[str] = None,
                           admin_nickname: Optional[str] = None, punish_type: Optional[PunishType] = None,
                           date_from: Optional[datetime.datetime] = None, date_to: Optional[datetime.datetime] = None,
                           limit: int = 100, offset: int = 0, include_cross_server: bool = False) -> PunishHistoryResponse:
        params = {
            "server_id": str(server_id),
            "player_nickname": player_nickname,
            "admin_nickname": admin_nickname,
            "punish_type": punish_type.value if punish_type else None,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None,
            "limit": str(limit),
            "offset": str(offset),
            "include_cross_server": str(include_cross_server).lower()
        }
        response = await self._request("GET", "player/punishes", params=params)
        return PunishHistoryResponse.model_validate(response)

    async def get_find_stats(self) -> FindStatsResponse:
        response = await self._request("GET", "internal/stats/find")
        return FindStatsResponse.model_validate(response)

    async def post_turnstile(self, captcha_token: str) -> None:
        await self._request("POST", "internal/turnstile", params={"captcha_token": captcha_token})

    async def get_account_token(self) -> Optional[str]:
        return await self._request("GET", "internal/account-token")

    async def update_players(self, server_id: int, players: List[dict]) -> List[str]:
        req = PlayersRequest(server_id=server_id, players=players)
        response = await self._request("POST", "internal/players", json_body=req.model_dump())
        return STR_LIST_ADAPTER.validate_python(response)

    async def update_players_extended(self, server_id: int, players: List[PlayerExtendedEntry]) -> None:
        body = [p.model_dump() for p in players]
        await self._request("POST", "internal/players/extended", params={"server_id": str(server_id)}, json_body=body)

    async def update_admins(self, server_id: int, admins: List[IngameAdminData]) -> None:
        body = [a.model_dump() for a in admins]
        await self._request("POST", "internal/admins", params={"server_id": str(server_id)}, json_body=body)

    async def update_leaders(self, server_id: int, leaders: List[IngameLeaderData]) -> None:
        body = [l.model_dump() for l in leaders]
        await self._request("POST", "internal/leaders", params={"server_id": str(server_id)}, json_body=body)

    async def update_deputies(self, server_id: int, deputies: List[IngameLeaderData]) -> None:
        body = [d.model_dump() for d in deputies]
        await self._request("POST", "internal/deputies", params={"server_id": str(server_id)}, json_body=body)

    async def update_judges(self, server_id: int, judges: List[IngameJudgeData]) -> None:
        body = [j.model_dump() for j in judges]
        await self._request("POST", "internal/judges", params={"server_id": str(server_id)}, json_body=body)

    async def update_map(self, server_id: int, zones: List[IngameMapData]) -> None:
        body = [z.model_dump() for z in zones]
        await self._request("POST", "internal/map", params={"server_id": str(server_id)}, json_body=body)

    async def update_interviews(self, server_id: int, interviews: List[IngameInterviewData]) -> None:
        body = [i.model_dump() for i in interviews]
        await self._request("POST", "internal/interviews", params={"server_id": str(server_id)}, json_body=body)

    async def update_salaries(self, server_id: int, salaries: Dict[str, List[RankSalaryEntry]]) -> None:
        req = FractionSalariesRequest(server_id=server_id, data=salaries)
        await self._request("POST", "internal/salaries", json_body=req.model_dump())

    async def update_members(self, server_id: int, members: Dict[str, List[IngameMemberEntry]]) -> None:
        body = {k: [m.model_dump() for m in v] for k, v in members.items()}
        await self._request("POST", "internal/members", params={"server_id": str(server_id)}, json_body=body)

    async def update_auth_token(self, server_id: int, token: str) -> None:
        await self._request("POST", "internal/auth", params={"server_id": str(server_id), "token": token})

    async def get_server_ip(self, host: str) -> str:
        return await self._request("GET", "internal/server-ip", params={"host": host})

    async def save_punish(self, punish_request: PunishRequest) -> None:
        await self._request("POST", "internal/punish", json_body=punish_request.model_dump())

    async def update_currency(self, server_id: int, currency: CurrencyRequest) -> None:
        await self._request("POST", "internal/currency", params={"server_id": str(server_id)}, json_body=currency.model_dump())

    async def publish_game_event(self, event_type: str, server_id: int, payload: Dict[str, Any], dedupe_key: Optional[str] = None, dedupe_ttl: int = 60) -> None:
        event = GameEventRequest(event_type=event_type, server_id=server_id, payload=payload, dedupe_key=dedupe_key, dedupe_ttl=dedupe_ttl)
        await self._request("POST", "internal/game-event", json_body=event.model_dump())

    async def get_items(self, item_type: Optional[int] = None, name: Optional[str] = None,
                        skin_id: Optional[int] = None, availability: Optional[Literal["tradeable", "rentable"]] = None,
                        server_id: Optional[int] = None, period: Literal['1d', '1w', '1m', '3m', '6m', '1y'] = '1m',
                        limit: int = 50, offset: int = 0, item_id: Optional[int] = None) -> ItemsResponse:
        params = {
            "item_id": str(item_id) if item_id is not None else None,
            "item_type": str(item_type) if item_type is not None else None,
            "name": name,
            "skin_id": str(skin_id) if skin_id is not None else None,
            "availability": availability,
            "server_id": str(server_id) if server_id is not None else None,
            "period": period,
            "limit": str(limit),
            "offset": str(offset)
        }
        response = await self._request("GET", "items/list", params=params)
        return ItemsResponse.model_validate(response)

    async def get_vehicles(self, name: Optional[str] = None, limit: int = 6, offset: int = 0) -> ItemsResponse:
        response = await self._request("GET", "items/vehicles", params={"name": name, "limit": str(limit), "offset": str(offset)})
        return ItemsResponse.model_validate(response)

    async def get_ghetto_rating(self, server_id: int) -> GhettoRatingResponse:
        response = await self._request("GET", "ingame/ghetto/rating", params={"server_id": str(server_id)})
        return GhettoRatingResponse.model_validate(response)

    async def get_ghetto_captures(self, server_id: int) -> GhettoCapturesResponse:
        response = await self._request("GET", "ingame/ghetto/captures", params={"server_id": str(server_id)})
        return GhettoCapturesResponse.model_validate(response)

    async def get_family_top(self, server_id: int) -> FamilyTopResponse:
        response = await self._request("GET", "ingame/family/top", params={"server_id": str(server_id)})
        return FamilyTopResponse.model_validate(response)

    async def get_family_captures(self, server_id: int) -> FamilyCapturesResponse:
        response = await self._request("GET", "ingame/family/captures", params={"server_id": str(server_id)})
        return FamilyCapturesResponse.model_validate(response)

    async def get_shops(self, server_id: Optional[int] = None, nickname: Optional[str] = None,
                        item_id: Optional[int] = None, min_price: Optional[int] = None,
                        max_price: Optional[int] = None, type: Optional[str] = None,
                        mod_level: Optional[int] = None, min_mod_level: Optional[int] = None,
                        min_count: Optional[int] = None,
                        limit: int = 50, offset: int = 0) -> ShopsResponse:
        params = {
            "server_id": str(server_id) if server_id is not None else None,
            "nickname": nickname,
            "item_id": str(item_id) if item_id is not None else None,
            "min_price": str(min_price) if min_price is not None else None,
            "max_price": str(max_price) if max_price is not None else None,
            "type": type,
            "mod_level": str(mod_level) if mod_level is not None else None,
            "min_mod_level": str(min_mod_level) if min_mod_level is not None else None,
            "min_count": str(min_count) if min_count is not None else None,
            "limit": str(limit),
            "offset": str(offset)
        }
        response = await self._request("GET", "items/shops", params=params)
        return ShopsResponse.model_validate(response)

    async def get_shop_deals(self, server_id: int, item_id: Optional[int] = None,
                             mod_level: Optional[int] = None, include_modded: bool = True,
                             min_profit: int = 0, min_discount: int = 0,
                             sort: Literal['profit', 'discount', 'price'] = 'profit',
                             limit: int = 20, offset: int = 0, all_deals: bool = False) -> MarketDealsResponse:
        params = {
            "server_id": str(server_id),
            "item_id": str(item_id) if item_id is not None else None,
            "mod_level": str(mod_level) if mod_level is not None else None,
            "include_modded": str(include_modded).lower(),
            "min_profit": str(min_profit),
            "min_discount": str(min_discount),
            "sort": sort,
            "limit": str(limit),
            "offset": str(offset),
            "all_deals": str(all_deals).lower()
        }
        response = await self._request("GET", "shops/deals", params=params)
        return MarketDealsResponse.model_validate(response)

    async def get_price_table(self, server_id: int, search: Optional[str] = None, item_id: Optional[int] = None,
                              mod_level: Optional[int] = None, margin_pct: int = 20, commission_pct: int = 0,
                              sort: Literal['popular', 'price_desc', 'price_asc', 'profit', 'name'] = 'popular',
                              limit: int = 100, offset: int = 0, with_icons: bool = True) -> Dict[str, Any]:
        params = {
            "server_id": str(server_id),
            "search": search,
            "item_id": str(item_id) if item_id is not None else None,
            "mod_level": str(mod_level) if mod_level is not None else None,
            "margin_pct": str(margin_pct),
            "commission_pct": str(commission_pct),
            "sort": sort,
            "limit": str(limit),
            "offset": str(offset),
            "with_icons": str(with_icons).lower()
        }
        return await self._request("GET", "items/price-table", params=params)

    async def get_price_details(self, server_id: int, item_id: int, mod_level: int = 0) -> Dict[str, Any]:
        params = {"server_id": str(server_id), "item_id": str(item_id), "mod_level": str(mod_level)}
        return await self._request("GET", "items/price", params=params)

    async def get_price_history(self, server_id: int, item_id: int, mod_level: int = 0, days: int = 30) -> Dict[str, Any]:
        params = {"server_id": str(server_id), "item_id": str(item_id), "mod_level": str(mod_level), "days": str(days)}
        return await self._request("GET", "items/price-history", params=params)

    async def get_item_sellers(self, item_id: int, mod_level: int = 0, server_id: Optional[int] = None,
                               days: int = 30, limit: int = 25) -> Dict[str, Any]:
        params = {"item_id": str(item_id), "mod_level": str(mod_level), "days": str(days), "limit": str(limit),
                  "server_id": str(server_id) if server_id is not None else None}
        return await self._request("GET", "items/sellers", params=params)

    async def get_market_trades(self, server_id: Optional[int] = None, nickname: Optional[str] = None,
                                action: Optional[Literal['sold', 'bought']] = None, item: Optional[str] = None,
                                date_from: Optional[datetime.datetime] = None, date_to: Optional[datetime.datetime] = None,
                                limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        params = {
            "server_id": str(server_id) if server_id is not None else None,
            "nickname": nickname,
            "action": action,
            "item": item,
            "date_from": date_from.isoformat() if date_from else None,
            "date_to": date_to.isoformat() if date_to else None,
            "limit": str(limit),
            "offset": str(offset)
        }
        return await self._request("GET", "shops/trades", params=params)

    async def get_top_sellers(self, server_id: Optional[int] = None, side: Optional[Literal['sell', 'buy']] = None,
                              days: int = 7, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
        params = {
            "server_id": str(server_id) if server_id is not None else None,
            "side": side,
            "days": str(days),
            "limit": str(limit),
            "offset": str(offset)
        }
        return await self._request("GET", "shops/top-sellers", params=params)

    async def get_item_market_details(self, item_id: int, server_id: int = 1000,
                                      period: Literal['1d', '1w', '1m', '3m', '6m', '1y'] = '1m') -> ItemMarketStatsResponse:
        params = {"item_id": str(item_id), "server_id": str(server_id), "period": period}
        response = await self._request("GET", "items/market", params=params)
        return ItemMarketStatsResponse.model_validate(response)

    async def get_marketplace_listings(self, server_id: Optional[int] = None, source: Optional[Literal["external", "user"]] = None,
                                       q: Optional[str] = None, object_type: Optional[str] = None, deal_type: Optional[str] = None,
                                       category_id: Optional[int] = None, min_price: Optional[int] = None, max_price: Optional[int] = None,
                                       sort: Literal["smart", "new", "price", "price_desc", "bumped"] = "smart",
                                       limit: int = 50, offset: int = 0, author: Optional[MarketplaceAuthorContext] = None) -> MarketplaceListingsResponse:
        if author is not None:
            request = MarketplaceListRequest(
                author=author,
                server_id=server_id,
                source=source,
                q=q,
                object_type=object_type,
                deal_type=deal_type,
                category_id=category_id,
                min_price=min_price,
                max_price=max_price,
                sort=sort,
                limit=limit,
                offset=offset,
            )
            response = await self._request("POST", "marketplace/list/context", json_body=request.model_dump(mode="json"))
            return MarketplaceListingsResponse.model_validate(response)

        params = {
            "server_id": str(server_id) if server_id is not None else None,
            "source": source,
            "q": q,
            "object_type": object_type,
            "deal_type": deal_type,
            "category_id": str(category_id) if category_id is not None else None,
            "min_price": str(min_price) if min_price is not None else None,
            "max_price": str(max_price) if max_price is not None else None,
            "sort": sort,
            "limit": str(limit),
            "offset": str(offset),
        }
        response = await self._request("GET", "marketplace/list", params=params)
        return MarketplaceListingsResponse.model_validate(response)

    async def get_marketplace_listing(self, target_key: str, author: Optional[MarketplaceAuthorContext] = None) -> MarketplaceListingResponse:
        params = {"target_key": target_key}
        if author is not None:
            params["author"] = author.model_dump_json()
        response = await self._request("GET", "marketplace/detail", params=params)
        return MarketplaceListingResponse.model_validate(response)

    async def get_marketplace_similar(self, server_id: int, q: Optional[str] = None,
                                      item_id: Optional[int] = None, category_id: Optional[int] = None,
                                      limit: int = 8) -> MarketplaceSimilarResponse:
        params = {
            "server_id": str(server_id),
            "q": q,
            "item_id": str(item_id) if item_id is not None else None,
            "category_id": str(category_id) if category_id is not None else None,
            "limit": str(limit),
        }
        response = await self._request("GET", "marketplace/similar", params=params)
        return MarketplaceSimilarResponse.model_validate(response)

    async def create_marketplace_listing(self, request: MarketplaceUserListingCreateRequest) -> MarketplaceListingResponse:
        response = await self._request("POST", "marketplace/listings", json_body=request.model_dump(mode="json"))
        return MarketplaceListingResponse.model_validate(response)

    async def patch_marketplace_listing(self, listing_id: int, request: MarketplaceUserListingPatchRequest) -> MarketplaceListingResponse:
        response = await self._request("PATCH", f"marketplace/listings/{listing_id}", json_body=request.model_dump(mode="json", exclude_unset=True))
        return MarketplaceListingResponse.model_validate(response)

    async def update_marketplace_listing_status(self, listing_id: int, request: MarketplaceListingActionRequest) -> MarketplaceListingResponse:
        response = await self._request("POST", f"marketplace/listings/{listing_id}/status", json_body=request.model_dump(mode="json"))
        return MarketplaceListingResponse.model_validate(response)

    async def get_my_marketplace_listings(self, author: MarketplaceAuthorContext) -> MarketplaceMyListingsResponse:
        response = await self._request("POST", "marketplace/me/listings", json_body=MarketplaceAuthorRequest(author=author).model_dump(mode="json"))
        return MarketplaceMyListingsResponse.model_validate(response)

    async def get_marketplace_moderation(self, status: str = "moderation", limit: int = 50, offset: int = 0) -> MarketplaceModerationListResponse:
        response = await self._request("GET", "marketplace/moderation", params={"status": status, "limit": str(limit), "offset": str(offset)})
        return MarketplaceModerationListResponse.model_validate(response)

    async def moderate_marketplace_listing(self, listing_id: int, request: MarketplaceModerationRequest) -> MarketplaceListingResponse:
        response = await self._request("POST", f"marketplace/listings/{listing_id}/moderation", json_body=request.model_dump(mode="json"))
        return MarketplaceListingResponse.model_validate(response)

    async def delete_marketplace_listing(self, listing_id: int, request: MarketplaceListingDeleteRequest) -> MarketplaceListingResponse:
        response = await self._request("DELETE", f"marketplace/listings/{listing_id}", json_body=request.model_dump(mode="json"))
        return MarketplaceListingResponse.model_validate(response)

    async def promote_marketplace_listing(self, request: MarketplacePromoteRequest) -> MarketplacePromoteResponse:
        response = await self._request("POST", "marketplace/promote", json_body=request.model_dump(mode="json"))
        return MarketplacePromoteResponse.model_validate(response)

    async def set_marketplace_favorite(self, request: MarketplaceFavoriteRequest) -> None:
        await self._request("POST", "marketplace/favorite", json_body=request.model_dump(mode="json"))

    async def track_marketplace_view(self, target_key: str) -> None:
        await self._request("POST", "marketplace/view", params={"target_key": target_key})

    async def track_marketplace_contact_click(self, request: MarketplaceContactClickRequest) -> None:
        await self._request("POST", "marketplace/contact-click", json_body=request.model_dump(mode="json"))

    async def get_items_history(self, item_id: Optional[int] = None, limit: int = 100, offset: int = 0) -> ItemsHistoryResponse:
        params = {
            "item_id": str(item_id) if item_id is not None else None,
            "limit": str(limit),
            "offset": str(offset)
        }
        response = await self._request("GET", "items/history", params=params)
        return ItemsHistoryResponse.model_validate(response)

    async def get_host_stats(self) -> HostStatsResponse:
        response = await self._request("GET", "internal/host_stats")
        return HostStatsResponse.model_validate(response)

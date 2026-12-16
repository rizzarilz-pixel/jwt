
# dev: @CGUTEAM
#                     ︵
#                    /'_/) 
#                   /¯../ 
#                  /'.../ 
#                 /¯../ 
#                /.. ./
#   ¸•´¯/´¯ /' ...'/´¯•¸  
# /'.../... /.... /.... /¯\
#('  (...´.(,.. ..(...../',    \
# \'.............. .......\'.    )      
#   \'....................._.•´/
#     \ ....................  /
#       \ .................. |
#         \  ............... |
#           \............... |
#             \ .............|
#               \............|
#                 \ .........|
#                   \ .......|
#                     \ .....|
#                       \ ...|
#                         \ .|
#                           \\
#                              \('-') 
#                                 |_|\
#                                 | |
from flask import Flask, request, jsonify
import requests
import time
from typing import Dict, Any

app = Flask(__name__)

class Handler:

    def __init__(self, timeout: int = 15):
        self.timeout = timeout
        self.session = requests.Session()
        adapter = requests.adapters.HTTPAdapter(
            pool_connections=50,
            pool_maxsize=50,
            max_retries=0,
        )
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def _normalize(self, data: Dict[str, Any], elapsed: float) -> Dict[str, Any]:

        access_token = (
            data.get("access_token") or data.get("accessToken")
            or data.get("access") or ""
        )
        open_id = (
            data.get("open_id") or data.get("openId")
            or data.get("openid") or ""
        )
        real_uid = (
            data.get("real_uid") or data.get("realUid")
            or data.get("uid") or data.get("account_id")
            or data.get("accountId") or data.get("user_id") or ""
        )
        token = (
            data.get("token") or data.get("jwt")
            or data.get("jwt_token") or data.get("jwtToken") or ""
        )

        if not token and access_token:
            token = access_token

        ok = bool(access_token or token)

        return {
            "access_token": access_token,
            "open_id": open_id,
            "status": "success" if ok else "error",
            "time": f"{elapsed:.2f}s",
            "token": token,
            "developer": "@shappno_004x",
        }

    def get_access_token_from_code(self, code: str) -> Dict[str, Any]:
        if not code:
            return self._normalize({"message": "code required"}, 0.0)

        start = time.perf_counter()
        try:
            r = self.session.get(
                "https://loginbp.officialgarena.online/token",
                params={"code": code},
                timeout=self.timeout
            )
            return self._normalize(r.json(), time.perf_counter() - start)
        except requests.exceptions.Timeout:
            return self._normalize({"message": "Request timed out"}, time.perf_counter() - start)
        except requests.exceptions.ConnectionError:
            return self._normalize({"message": "API unreachable"}, time.perf_counter() - start)
        except Exception as e:
            return self._normalize({"message": str(e)}, time.perf_counter() - start)

    def get_jwt_from_access_token(self, access_token: str) -> Dict[str, Any]:
        if not access_token:
            return self._normalize({"message": "access_token required"}, 0.0)

        start = time.perf_counter()
        try:
            r = self.session.get(
                "https://loginbp.officialgarena.online/token",
                params={"access": access_token},
                timeout=self.timeout
            )
            return self._normalize(r.json(), time.perf_counter() - start)
        except requests.exceptions.Timeout:
            return self._normalize({"message": "Request timed out"}, time.perf_counter() - start)
        except requests.exceptions.ConnectionError:
            return self._normalize({"message": "API unreachable"}, time.perf_counter() - start)
        except Exception as e:
            return self._normalize({"message": str(e)}, time.perf_counter() - start)

    def get_jwt_from_uid_password(self, uid: str, password: str) -> Dict[str, Any]:
        if not uid or not password:
            return self._normalize({"message": "uid and password required"}, 0.0)

        start = time.perf_counter()
        try:
            r = self.session.get(
                "https://loginbp.officialgarena.online/token",
                params={"uid": uid, "password": password},
                timeout=self.timeout
            )
            return self._normalize(r.json(), time.perf_counter() - start)
        except requests.exceptions.Timeout:
            return self._normalize({"message": "Request timed out"}, time.perf_counter() - start)
        except requests.exceptions.ConnectionError:
            return self._normalize({"message": "API unreachable"}, time.perf_counter() - start)
        except Exception as e:
            return self._normalize({"message": str(e)}, time.perf_counter() - start)

    def get_jwt_from_eat(self, eat_token: str) -> Dict[str, Any]:
        if not eat_token:
            return self._normalize({"message": "eat token required"}, 0.0)

        start = time.perf_counter()
        try:
            r = self.session.get(
                "https://loginbp.officialgarena.online/token",
                params={"eat": eat_token},
                timeout=self.timeout
            )
            return self._normalize(r.json(), time.perf_counter() - start)
        except requests.exceptions.Timeout:
            return self._normalize({"message": "Request timed out"}, time.perf_counter() - start)
        except requests.exceptions.ConnectionError:
            return self._normalize({"message": "API unreachable"}, time.perf_counter() - start)
        except Exception as e:
            return self._normalize({"message": str(e)}, time.perf_counter() - start)


handler = Handler(timeout=15)


@app.route('/cguget', methods=['GET'])
def token():
    code = request.args.get('code')
    access = request.args.get('access')
    uid = request.args.get('uid')
    password = request.args.get('password')
    eat = request.args.get('eat')

    if code:
        return jsonify(handler.get_access_token_from_code(code))

    if access:
        return jsonify(handler.get_jwt_from_access_token(access))

    if uid and password:
        return jsonify(handler.get_jwt_from_uid_password(uid, password))

    if eat:
        return jsonify(handler.get_jwt_from_eat(eat))

    return jsonify({
        "access_token": "",
        "open_id": "",
        "status": "error",
        "time": "0.00s",
        "token": "",
        "developer": "@cguteam",
    }), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

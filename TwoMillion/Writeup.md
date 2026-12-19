# TwoMillion - Linux - Easy

## Initial Recon
### Nmap Scan
PORT   STATE SERVICE
22/tcp open  ssh
80/tcp open  http

### Checking site
inviteapi.min.js handles the invite codes
Checking it we find: 
```
function makeInviteCode() {
    $.ajax({
        type: "POST",
        dataType: "json",
        url: '/api/v1/invite/how/to/generate',
        success: function (response) {
            console.log(response)
        },
        error: function (response) {
            console.log(response)
        }
    })
}
```

Calling it returns: 
```
{"0":200,"success":1,"data":{"data":"Va beqre gb trarengr gur vaivgr pbqr, znxr n CBFG erdhrfg gb \/ncv\/i1\/vaivgr\/trarengr","enctype":"ROT13"},"hint":"Data is encrypted ... We should probbably check the encryption type in order to decrypt it..."}
```

Decoding the data with [cryptii](https://cryptii.com/pipes/rot13-decoder/), we get:

`In order to generate the invite code, make a POST request to \/api\/v1\/invite\/generate`

Calling it will return a base64 encoded string:
`{"0":200,"success":1,"data":{"code":"RVJSTVctRDJTWEYtMkpYRVctTVVFSDY=","format":"encoded"}}`

---

## Exploitation
### Registering
Decoding the base64 code, we get something in the form of `ERRMW-D2SXF-2JXEW-...`
Now we can register.

### 
When we click on `Connection Pack` in Access, we get redirected to `http://2million.htb/api/v1/user/vpn/generate` and get an ovpn file.

Checking the endpoints through the wronlgy configured api (we can just check /api/v1):
```
{"v1":{"user":{"GET":{"\/api\/v1":"Route List","\/api\/v1\/invite\/how\/to\/generate":"Instructions on invite code generation","\/api\/v1\/invite\/generate":"Generate invite code","\/api\/v1\/invite\/verify":"Verify invite code","\/api\/v1\/user\/auth":"Check if user is authenticated","\/api\/v1\/user\/vpn\/generate":"Generate a new VPN configuration","\/api\/v1\/user\/vpn\/regenerate":"Regenerate VPN configuration","\/api\/v1\/user\/vpn\/download":"Download OVPN file"},"POST":{"\/api\/v1\/user\/register":"Register a new user","\/api\/v1\/user\/login":"Login with existing user"}},"admin":{"GET":{"\/api\/v1\/admin\/auth":"Check if user is admin"},"POST":{"\/api\/v1\/admin\/vpn\/generate":"Generate VPN for specific user"},"PUT":{"\/api\/v1\/admin\/settings\/update":"Update user settings"}}}}
```

We find that there is an endpoint /api/v1/admin/settings/update, that allows us to become admin

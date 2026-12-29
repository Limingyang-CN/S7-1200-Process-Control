'---------------------------------------------
'SUPCON  登录页面脚本
'  1) 登录有反馈  2) 成功跳转监控画面
'---------------------------------------------
Sub Button1_OnLButtonUp(nFlag, x, y)
	dim username
	dim userpsw
	dim bsuc

	username = Trim(name.GetCurText & "")
	userpsw  = Trim(psw.GetCurText & "")

	if username = "" then
		App.MsgBox "请输入用户名", "warning", 1
		exit sub
	end if

	if userpsw = "" then
		App.MsgBox "请输入密码", "warning", 1
		exit sub
	end if

	bsuc = App.login(username, userpsw, "Team0001")

	if bsuc = 0 then
		App.MsgBox "登录失败：账号、密码或用户组不正确", "warning", 1
		On Error Resume Next
		psw.SetCurText ""
		On Error GoTo 0
	else
		App.MsgBox "登录成功，欢迎 " & username, "warning", 1
		' 跳转到监控主画面：依次尝试几种接口，哪个能用哪个生效
		On Error Resume Next
		App.OpenPic "单机监控页面"
		if Err.Number <> 0 then
			Err.Clear
			App.ShowPic "单机监控页面"
		end if
		if Err.Number <> 0 then
			Err.Clear
			App.ChangePic "单机监控页面"
		end if
		if Err.Number <> 0 then
			Err.Clear
			App.GotoPic "单机监控页面"
		end if
		On Error GoTo 0
	end if
End Sub

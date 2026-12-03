"""Explicit recovery actions beside model errors; no automatic checkout or navigation."""
import re
from i18n import t


def recovery_kind(error):
    kind = getattr(error, 'kind', '')
    if kind in ('AUTH', 'QUOTA'):
        return kind
    text = str(error).lower()
    if re.search(r'\b401\b|\bauth\b|invalid[ _-]*(?:api[ _-]*)?(?:key|token)|(?:key|token).*expir|已过期|无效.*key', text):
        return 'AUTH'
    if re.search(r'\b402\b|\bquota\b|pre-consume quota|insufficient|low[ _-]*balance|quota[ _-]*exhaust|积分不足|积分不够|余额不足|额度不足', text):
        return 'QUOTA'
    return None


def user_message(error):
    """Plain user-facing copy for AUTH/QUOTA. Other errors keep their original text."""
    kind = recovery_kind(error)
    if kind == 'QUOTA':
        return t('quota_continue')
    if kind == 'AUTH':
        return t('session_expired')
    return str(error)


def action(app, error):
    kind = recovery_kind(error)
    if kind == 'QUOTA':
        return t('topup_btn'), lambda: app.open_billing('model_error')
    if kind == 'AUTH':
        return t('relogin_btn'), lambda: app.start_oauth_login(source='model_error')
    return None


def append_action(widget, app, error):
    recovery = action(app, error)
    if recovery:
        from tkinter import ttk
        text, command = recovery
        widget.configure(state='normal')
        widget.insert('end', '\n')
        widget.window_create('end', window=ttk.Button(widget, text=text, command=command))
        widget.see('end')
        widget.configure(state='disabled')


def show_error(parent, app, title, error):
    import tkinter as tk
    from tkinter import ttk
    dialog = tk.Toplevel(parent)
    dialog.title(title)
    dialog.transient(parent)
    ttk.Label(dialog, text=user_message(error), wraplength=480).pack(padx=20, pady=16)
    recovery = action(app, error)
    if recovery:
        text, command = recovery
        def recover():
            dialog.destroy()
            command()
        ttk.Button(dialog, text=text, command=recover).pack(pady=8)
    ttk.Button(dialog, text=t('storyboard_cancel'), command=dialog.destroy).pack(pady=8)

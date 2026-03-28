/**
 * LoginScreen — OTP login for Atlas.
 */
import React, { useState, useRef, useEffect } from 'react'
import { Phone, Mail, ArrowRight, RefreshCw } from 'lucide-react'

const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

const TRUST_POINTS = [
  { icon: '✈️', text: '500+ curated destinations worldwide' },
  { icon: '✦',  text: 'Honest advice, no hidden commissions' },
  { icon: '🔒', text: 'Your data stays private, always' },
  { icon: '🌍', text: 'Beach, mountains, cities — we cover it all' },
]

export default function LoginScreen({ onLogin }) {
  const [step, setStep] = useState('identifier')
  const [identifierType, setIdentifierType] = useState('phone')
  const [identifier, setIdentifier] = useState('')
  const [otp, setOtp] = useState(['', '', '', '', '', ''])
  const [rememberMe, setRememberMe] = useState(true)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [devOtp, setDevOtp] = useState('')
  const [resendTimer, setResendTimer] = useState(0)
  const [successData, setSuccessData] = useState(null)
  const [validationMsg, setValidationMsg] = useState('')

  const otpRefs = useRef([])
  const identifierRef = useRef(null)

  const validate = (value, type) => {
    const v = value.trim()
    if (!v) return ''
    if (type === 'email') return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? '' : 'Please enter a valid email'
    const digits = v.replace(/[\s\-().+]/g, '')
    const core = digits.startsWith('91') && digits.length === 12 ? digits.slice(2)
      : digits.startsWith('0') && digits.length === 11 ? digits.slice(1) : digits
    return /^[6-9]\d{9}$/.test(core) ? '' : 'Enter a valid 10-digit mobile number'
  }

  useEffect(() => { identifierRef.current?.focus() }, [])
  useEffect(() => { if (resendTimer <= 0) return; const t = setTimeout(() => setResendTimer(v => v - 1), 1000); return () => clearTimeout(t) }, [resendTimer])
  useEffect(() => { if (step === 'otp') setTimeout(() => otpRefs.current[0]?.focus(), 100) }, [step])

  const handleRequestOTP = async (e) => {
    e.preventDefault()
    const msg = validate(identifier, identifierType)
    if (msg) { setValidationMsg(msg); return }
    setError(''); setLoading(true)
    try {
      const res = await fetch(`${BASE_URL}/auth/request-otp`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ identifier: identifier.trim(), identifier_type: identifierType }),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Failed to send OTP')
      if (data.dev_otp) setDevOtp(data.dev_otp)
      setResendTimer(30); setStep('otp'); setOtp(['', '', '', '', '', ''])
    } catch (err) { setError(err.message) } finally { setLoading(false) }
  }

  const handleOtpChange = (index, value) => {
    const char = value.replace(/\D/g, '').slice(-1)
    const next = [...otp]; next[index] = char; setOtp(next)
    if (char && index < 5) otpRefs.current[index + 1]?.focus()
    if (char && index === 5 && next.join('').length === 6) handleVerifyOTP(next.join(''))
  }

  const handleOtpKeyDown = (index, e) => {
    if (e.key === 'Backspace' && !otp[index] && index > 0) otpRefs.current[index - 1]?.focus()
    if (e.key === 'Enter') { const code = otp.join(''); if (code.length === 6) handleVerifyOTP(code) }
  }

  const handleOtpPaste = (e) => {
    const paste = e.clipboardData.getData('text').replace(/\D/g, '').slice(0, 6)
    if (paste.length === 6) { setOtp(paste.split('')); setTimeout(() => otpRefs.current[5]?.focus(), 50); handleVerifyOTP(paste) }
    e.preventDefault()
  }

  const handleVerifyOTP = async (code) => {
    setError(''); setLoading(true)
    try {
      const res = await fetch(`${BASE_URL}/auth/verify-otp`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ identifier: identifier.trim(), identifier_type: identifierType, code: code || otp.join(''), remember_me: rememberMe }),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Verification failed')
      setSuccessData(data); setStep('success')
      setTimeout(() => onLogin(data), 1400)
    } catch (err) {
      setError(err.message); setOtp(['', '', '', '', '', ''])
      setTimeout(() => otpRefs.current[0]?.focus(), 50)
    } finally { setLoading(false) }
  }

  const handleResend = async () => {
    if (resendTimer > 0) return
    setDevOtp(''); setError(''); setLoading(true)
    try {
      const res = await fetch(`${BASE_URL}/auth/request-otp`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ identifier: identifier.trim(), identifier_type: identifierType }),
      })
      const data = await res.json()
      if (data.dev_otp) setDevOtp(data.dev_otp)
      setResendTimer(30); setOtp(['', '', '', '', '', ''])
      setTimeout(() => otpRefs.current[0]?.focus(), 50)
    } catch { setError('Could not resend. Please try again.') } finally { setLoading(false) }
  }

  return (
    <div className="login-page">
      <div className="login-left">
        <div className="login-left-inner">
          <div className="login-left-logo">
            <div style={{ width: 48, height: 48, borderRadius: 13, background: 'linear-gradient(135deg, #0e7490, #164e63)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22, color: '#fff' }}>✦</div>
            <div>
              <div className="login-left-brand">Atlas</div>
              <div className="login-left-sub">AI Travel Planner</div>
            </div>
          </div>
          <div className="login-left-hero">
            <div className="login-left-headline">Your honest friend<br />who's been<br />everywhere.</div>
            <div className="login-left-tagline">No fluff. No commissions. Just straight talk about the best trips for your budget and style.</div>
          </div>
          <div className="login-left-trust">
            {TRUST_POINTS.map((pt, i) => (
              <div key={i} className="login-trust-item">
                <span className="login-trust-icon">{pt.icon}</span>
                <span>{pt.text}</span>
              </div>
            ))}
          </div>
          <div className="login-left-city">🌍 Worldwide · Budget to Luxury</div>
        </div>
      </div>

      <div className="login-right">
        <div className="login-form-panel">
          {step === 'success' ? (
            <div className="login-success-state">
              <div className="login-success-icon">✓</div>
              <div className="login-form-heading" style={{ marginTop: 12 }}>
                {successData?.name ? `Welcome back, ${successData.name}! 👋` : 'Welcome to Atlas! 🎉'}
              </div>
              <div className="login-form-sub" style={{ marginTop: 6 }}>Setting things up…</div>
            </div>
          ) : step === 'identifier' ? (
            <>
              <div className="login-form-heading">Hello! 👋</div>
              <div className="login-form-sub">Enter your phone or email to get started.</div>
              <div className="login-type-toggle">
                <button className={`login-type-btn ${identifierType === 'phone' ? 'active' : ''}`} onClick={() => { setIdentifierType('phone'); setIdentifier(''); setError(''); setValidationMsg('') }}>
                  <Phone size={14} /> Phone
                </button>
                <button className={`login-type-btn ${identifierType === 'email' ? 'active' : ''}`} onClick={() => { setIdentifierType('email'); setIdentifier(''); setError(''); setValidationMsg('') }}>
                  <Mail size={14} /> Email
                </button>
              </div>
              <form onSubmit={handleRequestOTP} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
                <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                  <input ref={identifierRef} type={identifierType === 'email' ? 'email' : 'tel'}
                    inputMode={identifierType === 'phone' ? 'numeric' : 'email'}
                    placeholder={identifierType === 'phone' ? '+91 98765 43210' : 'you@example.com'}
                    value={identifier} onChange={e => { setIdentifier(e.target.value); setError(''); if (e.target.value.length > 4) setValidationMsg(validate(e.target.value, identifierType)); else setValidationMsg('') }}
                    className={`login-input${(error || validationMsg) ? ' input-error' : ''}`} disabled={loading} />
                  {validationMsg && <div className="login-validation-msg">⚠ {validationMsg}</div>}
                </div>
                <label className="login-remember">
                  <div className={`login-toggle${rememberMe ? ' on' : ''}`} onClick={() => setRememberMe(v => !v)}><div className="login-toggle-knob" /></div>
                  <span>Keep me logged in on this device</span>
                </label>
                {error && <div className="login-error">{error}</div>}
                <button type="submit" className="login-submit-btn" disabled={loading || !identifier.trim() || !!validationMsg}>
                  {loading ? 'Sending…' : <><span>Send verification code</span> <ArrowRight size={16} /></>}
                </button>
              </form>
              <div className="login-footnote">By continuing, you agree to our Terms of Service and Privacy Policy.</div>
            </>
          ) : (
            <>
              <div className="login-form-heading">{identifierType === 'phone' ? 'Check your phone 📱' : 'Check your inbox 📧'}</div>
              <div className="login-form-sub">We sent a 6-digit code to <strong>{identifier}</strong>.{' '}
                <button className="login-change-link" onClick={() => { setStep('identifier'); setError(''); setDevOtp('') }}>Change</button>
              </div>
              {devOtp && <div className="login-dev-otp">🔐 Code: <strong style={{ fontSize: 18, letterSpacing: 3 }}>{devOtp}</strong></div>}
              <div className="otp-boxes" onPaste={handleOtpPaste}>
                {otp.map((digit, i) => (
                  <input key={i} ref={el => otpRefs.current[i] = el} type="text" inputMode="numeric" maxLength={1}
                    value={digit} onChange={e => handleOtpChange(i, e.target.value)} onKeyDown={e => handleOtpKeyDown(i, e)}
                    className={`otp-box${error ? ' input-error' : ''}${digit ? ' filled' : ''}`} disabled={loading} />
                ))}
              </div>
              {error && <div className="login-error" style={{ textAlign: 'center' }}>{error}</div>}
              <button className="login-submit-btn" disabled={loading || otp.join('').length < 6} onClick={() => handleVerifyOTP()}>
                {loading ? 'Verifying…' : <><span>Verify & continue</span> <ArrowRight size={16} /></>}
              </button>
              <button className="login-resend-btn" onClick={handleResend} disabled={resendTimer > 0 || loading}>
                <RefreshCw size={12} />
                {resendTimer > 0 ? `Resend in ${resendTimer}s` : "Didn't get it? Resend"}
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  )
}

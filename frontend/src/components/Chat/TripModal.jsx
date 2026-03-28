import React, { useState } from 'react'
import { X, Calendar, Phone, Users, MapPin, Clock } from 'lucide-react'

const TRIP_PURPOSES = [
  { value: 'HONEYMOON', label: '💑 Honeymoon' },
  { value: 'FAMILY',    label: '👨‍👩‍👧 Family' },
  { value: 'FRIENDS',   label: '🎉 Friends' },
  { value: 'SOLO',      label: '🎒 Solo' },
  { value: 'CORPORATE', label: '💼 Corporate' },
]

function today() {
  return new Date().toISOString().split('T')[0]
}

export default function TripModal({ destinationId, destinationName, sessionKey, onSubmit, onClose }) {
  const [form, setForm] = useState({
    destination_id: destinationId,
    destination_name: destinationName,
    traveler_name: '',
    phone: '',
    travel_date: '',
    num_travelers: 2,
    duration_days: 7,
    trip_purpose: 'FRIENDS',
    notes: '',
  })
  const [submitting, setSubmitting] = useState(false)
  const [errors, setErrors] = useState({})

  function set(field, value) {
    setForm(prev => ({ ...prev, [field]: value }))
    setErrors(prev => ({ ...prev, [field]: undefined }))
  }

  function validate() {
    const errs = {}
    if (!form.traveler_name.trim()) errs.traveler_name = 'Name is required'
    if (!form.phone.trim() || !/^\+?[\d\s\-]{8,15}$/.test(form.phone)) errs.phone = 'Enter a valid phone number'
    if (!form.travel_date) errs.travel_date = 'Please select a travel date'
    return errs
  }

  async function handleSubmit(e) {
    e.preventDefault()
    const errs = validate()
    if (Object.keys(errs).length) { setErrors(errs); return }
    setSubmitting(true)
    try {
      await onSubmit({ ...form, session_key: sessionKey || 'guest' })
    } catch {
      setErrors({ submit: 'Booking failed. Please try again.' })
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div className="modal-overlay" onClick={e => e.target === e.currentTarget && onClose()}>
      <div className="modal-card">
        <div className="modal-header">
          <div>
            <div className="modal-title">✈️ Plan this Trip</div>
            <div className="modal-subtitle">
              <MapPin size={12} style={{ display: 'inline', marginRight: 4 }} />
              {destinationName}
            </div>
          </div>
          <button className="modal-close-btn" onClick={onClose}><X size={18} /></button>
        </div>

        <form onSubmit={handleSubmit} className="booking-form">
          <div className="booking-form-field">
            <label>Your Name</label>
            <input type="text" placeholder="Full name" value={form.traveler_name}
              onChange={e => set('traveler_name', e.target.value)}
              className={errors.traveler_name ? 'input-error' : ''} />
            {errors.traveler_name && <span className="field-error">{errors.traveler_name}</span>}
          </div>

          <div className="booking-form-field">
            <label><Phone size={12} style={{ display: 'inline', marginRight: 4 }} />Phone Number</label>
            <input type="tel" placeholder="+91 98765 43210" value={form.phone}
              onChange={e => set('phone', e.target.value)}
              className={errors.phone ? 'input-error' : ''} />
            {errors.phone && <span className="field-error">{errors.phone}</span>}
          </div>

          <div className="booking-form-row">
            <div className="booking-form-field">
              <label><Calendar size={12} style={{ display: 'inline', marginRight: 4 }} />Travel Date</label>
              <input type="date" min={today()} value={form.travel_date}
                onChange={e => set('travel_date', e.target.value)}
                className={errors.travel_date ? 'input-error' : ''} />
              {errors.travel_date && <span className="field-error">{errors.travel_date}</span>}
            </div>
            <div className="booking-form-field">
              <label><Clock size={12} style={{ display: 'inline', marginRight: 4 }} />Duration (days)</label>
              <div className="visitors-stepper">
                <button type="button" onClick={() => set('duration_days', Math.max(1, form.duration_days - 1))}>−</button>
                <span>{form.duration_days}</span>
                <button type="button" onClick={() => set('duration_days', Math.min(60, form.duration_days + 1))}>+</button>
              </div>
            </div>
          </div>

          <div className="booking-form-field">
            <label><Users size={12} style={{ display: 'inline', marginRight: 4 }} />Number of Travelers</label>
            <div className="visitors-stepper">
              <button type="button" onClick={() => set('num_travelers', Math.max(1, form.num_travelers - 1))}>−</button>
              <span>{form.num_travelers}</span>
              <button type="button" onClick={() => set('num_travelers', Math.min(30, form.num_travelers + 1))}>+</button>
            </div>
          </div>

          <div className="booking-form-field">
            <label>Trip Purpose</label>
            <div className="purpose-options">
              {TRIP_PURPOSES.map(opt => (
                <label key={opt.value} className={`purpose-option ${form.trip_purpose === opt.value ? 'selected' : ''}`}>
                  <input type="radio" name="trip_purpose" value={opt.value}
                    checked={form.trip_purpose === opt.value} onChange={() => set('trip_purpose', opt.value)} />
                  {opt.label}
                </label>
              ))}
            </div>
          </div>

          <div className="booking-form-field">
            <label>Any specific requests? (optional)</label>
            <textarea placeholder="e.g. vegetarian meals, wheelchair access, adventure activities..."
              value={form.notes} onChange={e => set('notes', e.target.value)}
              rows={2} style={{ resize: 'vertical', width: '100%', padding: '8px 12px', borderRadius: 8, border: '1px solid var(--border)', fontSize: 13, fontFamily: 'var(--font)' }} />
          </div>

          {errors.submit && <div className="field-error" style={{ marginBottom: 8 }}>{errors.submit}</div>}

          <div className="modal-actions">
            <button type="button" className="modal-cancel-btn" onClick={onClose}>Cancel</button>
            <button type="submit" className="modal-submit-btn" disabled={submitting}>
              {submitting ? 'Sending…' : '✓ Send Enquiry'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

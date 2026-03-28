import React, { useState } from 'react'
import { Star, ChevronDown, ChevronUp, MapPin, Globe, Calendar, Clock } from 'lucide-react'

function formatInr(amount) {
  if (!amount) return 'N/A'
  if (amount >= 100000) return `₹${(amount / 100000).toFixed(1)}L`
  return `₹${amount.toLocaleString()}`
}

function TypeTag({ type }) {
  const styles = {
    Beach:     { color: '#0891b2', bg: 'rgba(8,145,178,0.1)' },
    Mountain:  { color: '#16a34a', bg: 'rgba(22,163,74,0.1)' },
    City:      { color: '#7c3aed', bg: 'rgba(124,58,237,0.1)' },
    Adventure: { color: '#d97706', bg: 'rgba(217,119,6,0.1)' },
    Cultural:  { color: '#db2777', bg: 'rgba(219,39,119,0.1)' },
    Wildlife:  { color: '#059669', bg: 'rgba(5,150,105,0.1)' },
  }
  const s = styles[type] || { color: '#64748b', bg: 'rgba(100,116,139,0.1)' }
  return (
    <span style={{ fontSize: 10.5, fontWeight: 700, padding: '2px 9px', borderRadius: 20, background: s.bg, color: s.color }}>
      {type}
    </span>
  )
}

export default function DestinationCard({ card, onBookTrip }) {
  const [showMore, setShowMore] = useState(false)
  const [imgError, setImgError] = useState(false)

  const {
    name, country, region, destination_type, budget_per_person_min, budget_per_person_max,
    best_months, duration_recommended, atlas_pitch, atlas_highlights, atlas_cautions,
    avg_rating, highlight_tags, media_url, visa_info
  } = card

  let highlights = []
  let cautions = []
  try { highlights = typeof atlas_highlights === 'string' ? JSON.parse(atlas_highlights) : (atlas_highlights || []) } catch { highlights = atlas_highlights ? [atlas_highlights] : [] }
  try { cautions = typeof atlas_cautions === 'string' ? JSON.parse(atlas_cautions) : (atlas_cautions || []) } catch { cautions = atlas_cautions ? [atlas_cautions] : [] }

  return (
    <div className="property-card fade-in">
      {media_url && !imgError ? (
        <img src={media_url} alt="" className="card-image" onError={() => setImgError(true)} />
      ) : (
        <div className="card-image-placeholder">
          <Globe size={28} color="rgba(255,255,255,0.55)" />
        </div>
      )}

      <div className="card-body">
        <div className="card-header-row">
          <div className="card-name">{name}</div>
          {destination_type && <TypeTag type={destination_type} />}
        </div>

        <div className="card-locality">
          <MapPin size={11} style={{ display: 'inline', verticalAlign: 'middle', marginRight: 3 }} />
          {country}{region ? ` · ${region}` : ''}
        </div>

        <div className="card-price">
          <span style={{ fontSize: 16 }}>{formatInr(budget_per_person_min)}</span>
          {budget_per_person_max && budget_per_person_max !== budget_per_person_min && (
            <span style={{ fontSize: 13, color: 'var(--text-secondary)', fontWeight: 500 }}>
              {' – '}{formatInr(budget_per_person_max)}
            </span>
          )}
          <span style={{ fontSize: 11, color: 'var(--text-muted)', marginLeft: 4 }}>/ person</span>
        </div>

        <div style={{ display: 'flex', gap: 12, marginBottom: 8, flexWrap: 'wrap' }}>
          {best_months && (
            <div style={{ fontSize: 11, color: 'var(--text-secondary)', display: 'flex', alignItems: 'center', gap: 4 }}>
              <Calendar size={11} /> {best_months}
            </div>
          )}
          {duration_recommended && (
            <div style={{ fontSize: 11, color: 'var(--text-secondary)', display: 'flex', alignItems: 'center', gap: 4 }}>
              <Clock size={11} /> {duration_recommended}
            </div>
          )}
        </div>

        {avg_rating && (
          <div className="card-rating" style={{ marginBottom: 8 }}>
            <Star size={11} fill="#d97706" color="#d97706" />
            <span>{avg_rating.toFixed(1)}</span>
          </div>
        )}

        {atlas_pitch && (
          <p className="card-pitch">{atlas_pitch.slice(0, 110)}{atlas_pitch.length > 110 ? '…' : ''}</p>
        )}

        {showMore && (
          <div className="card-more fade-in">
            {atlas_pitch && atlas_pitch.length > 110 && <p className="card-more-pitch">{atlas_pitch}</p>}

            {highlights.length > 0 && (
              <div className="card-more-section highlight-section">
                <div className="card-more-section-title">✅ Why you'll love it</div>
                {highlights.map((h, i) => <div key={i} className="card-more-item">{h}</div>)}
              </div>
            )}

            {cautions.length > 0 && (
              <div className="card-more-section caution-section">
                <div className="card-more-section-title">⚠️ Watch out for</div>
                {cautions.map((c, i) => <div key={i} className="card-more-item">{c}</div>)}
              </div>
            )}

            {visa_info && (
              <div style={{ marginTop: 8, fontSize: 11, color: 'var(--text-secondary)', padding: '6px 8px', background: 'var(--bg-surface2)', borderRadius: 6 }}>
                🛂 {visa_info}
              </div>
            )}

            {highlight_tags?.length > 0 && (
              <div className="card-tags" style={{ marginTop: 8 }}>
                {highlight_tags.map((t, i) => <span key={i} className="card-tag">{t}</span>)}
              </div>
            )}
          </div>
        )}
      </div>

      <div className="card-actions">
        <span className="card-know-more" onClick={() => setShowMore(v => !v)}>
          {showMore ? <>Less <ChevronUp size={11} /></> : <>Know more <ChevronDown size={11} /></>}
        </span>
        {onBookTrip && (
          <button className="card-action-primary" onClick={() => onBookTrip(card.id, card.name)}>
            <Calendar size={13} />
            Plan this trip
          </button>
        )}
      </div>
    </div>
  )
}

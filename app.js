const STORAGE_KEY = 'campaignState_v1'

const defaultState = {
  supportersCount: 124,
  totalPledged: 5200,
  comments: [
    {name:'Alex', text:'Looks great — excited!'},
    {name:'Sam', text:'Can’t wait to receive mine.'}
  ]
}

function loadState(){
  try{const raw = localStorage.getItem(STORAGE_KEY); if(raw) return JSON.parse(raw)}catch(e){}
  return defaultState
}

function saveState(state){
  try{localStorage.setItem(STORAGE_KEY, JSON.stringify(state))}catch(e){}
}

const state = loadState()

// DOM refs
const supportersCountEl = document.getElementById('supportersCount')
const totalPledgedEl = document.getElementById('totalPledged')
const presets = document.querySelectorAll('.preset')
const customAmountInput = document.getElementById('customAmount')
const supportBtn = document.getElementById('supportBtn')
const commentsList = document.getElementById('commentsList')
const commentForm = document.getElementById('commentForm')
const commentName = document.getElementById('commentName')
const commentText = document.getElementById('commentText')

function formatMoney(n){return '$'+Number(n).toLocaleString()}

function updateUI(){
  supportersCountEl.textContent = state.supportersCount
  totalPledgedEl.textContent = formatMoney(state.totalPledged)
  // comments
  commentsList.innerHTML = ''
  state.comments.slice().reverse().forEach(c=>{
    const d = document.createElement('div'); d.className='comment'
    const meta = document.createElement('div'); meta.className='meta'; meta.textContent = c.name
    const p = document.createElement('div'); p.textContent = c.text
    d.appendChild(meta); d.appendChild(p); commentsList.appendChild(d)
  })
}

function addSupport(amount){
  amount = Math.max(1, Math.round(Number(amount)||0))
  state.supportersCount += 1
  state.totalPledged += amount
  saveState(state)
  updateUI()
  // quick feedback
  supportBtn.textContent = 'Thanks!'
  setTimeout(()=> supportBtn.textContent = 'Support this project', 1500)
}

presets.forEach(b=> b.addEventListener('click', ()=>{
  const amt = b.dataset.amount
  customAmountInput.value = amt
  // highlight (simple)
  presets.forEach(x=>x.classList.remove('active'))
  b.classList.add('active')
}))

supportBtn.addEventListener('click', ()=>{
  const amt = customAmountInput.value || 0
  if(Number(amt) <= 0){
    alert('Please enter an amount or choose a preset')
    return
  }
  addSupport(amt)
})

commentForm.addEventListener('submit', e=>{
  e.preventDefault()
  const name = commentName.value.trim() || 'Anonymous'
  const text = commentText.value.trim()
  if(!text) return
  state.comments.push({name,text})
  saveState(state)
  commentName.value=''; commentText.value=''
  updateUI()
})

// initial render
updateUI()

const numbers = [1, 2, 3, 4, 5, 6]

const results = numbers.map((number)=>{
    return number
})

console.log(results)

[1, 2, 3, 4, 5, 6]

// ===================
const patients = [
    {id: 1, name: 'Bobby Axelrod'},
    {id: 2, name: 'Declan Rice'},
    {id: 3, name: 'Harry Kane'}
]
const declan = patients.filter((patient)=>{
    return patient.name === 'Harry Kane'
})

const namePatients = patients.map((patient)=>(
    <p key ={patient.id}>{patient.name}</p>
))

const patientNames = patients.map((patient)=>{
    return patient.name
})

[
    'Bobby Axelrod',
    'Declan Rice',
    'Harry Kane'
]



cosole.log(patientNames)

// =========================
const nambas = [12, 23, 54, 65, 23]
const namba = nambas.filter((number)=>{
    return number > 25
})
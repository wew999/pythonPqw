<script setup>
import {ref, reactive, watch, onMounted} from "vue"
import axios from 'axios'
// press from 'express'
//const router = express.Router();


const tasks = ref([])
const API_URL = 'http://localhost:8000/api/dbhappy/'
const fetchHappy = () => axios.get(API_URL).then(res => tasks.value = res.data)
const editingTask = ref(null)
//pipiska


const updateTask = () => {
  axios.put(`${API_URL}${editingTask.value.id}/`, editingTask.value).then(() => {
    fetchHappy()
    editingTask.value = null
  })
}
const deleteTask = (id) => axios.delete(`${API_URL}${id}/`).then(fetchTasks)

let checkArray = ref([])
const dispBool = ref(false)
const inpInp = ref(localStorage.getItem('inpOne') || '')
const inpCheck = ref(localStorage.getItem('inpTwo') || '')
const inpHash = ref(localStorage.getItem('inpThree') || '')
const inpDate = ref(localStorage.getItem('inpFour') || '')
const inpDate2 = ref(localStorage.getItem('inpFive') || '')
const inpMail = ref(localStorage.getItem('inpSix') || '')
const inpMonth = ref(localStorage.getItem('inpSeven') || '')
const inpNum = ref(localStorage.getItem('inpEight') || '')
const inpPass = ref(localStorage.getItem('inpNine') || '')
const inpRad = ref(localStorage.getItem('inpTen') || '')
const inpRang = ref(localStorage.getItem('inpEleven') || '')
const inpSear = ref(localStorage.getItem('inpTwelve') || '')
const inpTel = ref(localStorage.getItem('inpThirteen') || '')
const inpTime = ref(localStorage.getItem('inpFourteen') || '')
const inpURL = ref(localStorage.getItem('inpFifteen') || '')
const inpWeek = ref(localStorage.getItem('inpSixteen') || '')
const files = ref([])
const imagePreview = ref('')
let file
const newForm = ref({
  inpinp: inpInp.value,
  inpcheck: inpCheck.value,
  inphash: inpHash.value,
  inpdate: inpDate.value,
  inpdatetwo: inpDate2.value,
  inpmail: inpMail.value,
  inpmonth: inpMonth.value,
  inpnum: inpNum.value,
  inppass: inpPass.value,
  inprad: inpRad.value,
  inprang: inpRang.value,
  inpsear: inpSear.value,
  inptel: inpTel.value,
  inptime: inpTime.value,
  inpurl: inpURL.value,
  inpweek: inpWeek.value
})

onMounted(() => {
  fetchHappy()
})

const createTask = () => {
  axios.post(API_URL, newForm.value).then(() => {
    fetchHappy()
  })}




function disp() {
  dispBool.value = true
  console.log(newForm.value)
}


const tt = (e) => {
  file = e.target.files[0]
  if (file) {
    imagePreview.value = URL.createObjectURL(file)
  } else {
    imagePreview.value = null
  }
}

watch(inpInp, async (newV, oldV) => {
  localStorage.setItem('inpOne', newV)
  console.log(newV)
})
watch(inpCheck, async (newV, oldV) => {
  localStorage.setItem('inpTwo', newV)
  console.log(newV)
})
watch(inpHash, async (newV, oldV) => {
  localStorage.setItem('inpThree', newV)
  console.log(newV)
})
watch(inpDate, async (newV, oldV) => {
  localStorage.setItem('inpFour', newV)
  console.log(newV)
})
watch(inpDate2, async (newV, oldV) => {
  localStorage.setItem('inpFive', newV)
  console.log(newV)
})
watch(inpMail, async (newV, oldV) => {
  localStorage.setItem('inpSix', newV)
  console.log(newV)
})
watch(inpMonth, async (newV, oldV) => {
  localStorage.setItem('inpSeven', newV)
  console.log(newV)
})
watch(inpNum, async (newV, oldV) => {
  localStorage.setItem('inpEight', newV)
  console.log(newV)
})
watch(inpPass, async (newV, oldV) => {
  localStorage.setItem('inpNine', newV)
  console.log(newV)
})
watch(inpRad, async (newV, oldV) => {
  localStorage.setItem('inpTen', newV)
  console.log(newV)
})
watch(inpRang, async (newV, oldV) => {
  localStorage.setItem('inpEleven', newV)
  console.log(newV)
})
watch(inpSear, async (newV, oldV) => {
  localStorage.setItem('inpTwelve', newV)
  console.log(newV)
})
watch(inpTel, async (newV, oldV) => {
  localStorage.setItem('inpThirteen', newV)
  console.log(newV)
})
watch(inpTime, async (newV, oldV) => {
  localStorage.setItem('inpFourteen', newV)
  console.log(newV)
})
watch(inpURL, async (newV, oldV) => {
  localStorage.setItem('inpFifteen', newV)
  console.log(newV)
})
watch(inpWeek, (newV) => {
  localStorage.setItem('inpSixteen', newV)
})

</script>
<template>
  <!-- <label for="">  <input type="" id="" v-model=""></label> -->
  <!---->
  <div id="background">
    <h1>Хранилище данных</h1>
    <div id="bogdan">
      <form @submit.prevent="createTask">
        <fieldset>
          <input v-model="inpInp" value="Ячейка для текстовых данных">
        </fieldset>
        <fieldset>
          <label for="ch1">Логика<input id="ch1" type="checkbox" v-model="inpCheck"></label>
        </fieldset>
        <fieldset>
          <label for="ch1.5"> Вариант 1<input id="ch1.5" value="Вариант 1" type="checkbox" v-model="checkArray"></label>
          <label for="ch2"> Вариант 2<input id="ch2" value="Вариант 2" type="checkbox" v-model="checkArray"></label>
          <label for="ch3"> Вариант 3<input id="ch3" value="Вариант 3" type="checkbox" v-model="checkArray"></label>
        </fieldset>
        <fieldset>
          <label for="pallete"> Палитра <input type="color" id="pallete" v-model="inpHash"></label>
        </fieldset>
        <fieldset>
          <label for="dt"> Дата <input type="date" id="dt" v-model="inpDate"></label>
        </fieldset>
        <fieldset>
          <label for="dtl"> Дата (Локальная) <input type="datetime-local" id="dtl" v-model="inpDate2"></label>
        </fieldset>
        <fieldset>
          <label for="em"> Почта <input type="email" id="em" v-model="inpMail"></label>
        </fieldset>
        <!--Как получить файл?-->
        <fieldset>
          <label for="fl"> Файл <input type="file" id="fl" @input="tt"></label>
        </fieldset>
        <!---->
        <fieldset>
          <label for="imgg"> Месяц <input type="month" id="imgg" v-model="inpMonth"></label>
        </fieldset>
        <fieldset>
          <label for="num"> Номер <input type="number" id="num" v-model="inpNum"></label>
        </fieldset>
        <fieldset>
          <label for="pass"> Пароль <input type="password" id="pass" v-model="inpPass"></label>
        </fieldset>
        <fieldset>
          <label> Радио кнопки. Кто?</label>
          <label for="rad1"> Ты <input type="radio" id="rad1" value="Ты" v-model="inpRad" checked></label>
          <label for="rad2"> Я <input type="radio" id="rad2" value="Я" v-model="inpRad"></label>
          <label for="rad3"> Ты и я <input type="radio" id="rad3" value="Ты и я" v-model="inpRad"></label>
        </fieldset>
        <fieldset>
          <label for="rand">Радиус: 1 <input type="range" id="rang" min="1" max="50" v-model="inpRang"> 50</label>
        </fieldset>
        <fieldset>
          <label for="srcc"> Поиск (Просто текстовый инпут) <input type="search" id="srcc" v-model="inpSear"></label>
        </fieldset>
        <fieldset>
          <label for="tt"> Телефон <input type="tel" id="tt" v-model="inpTel"></label>
        </fieldset>
        <fieldset>
          <label for="ttime"> Время <input type="time" id="ttime" v-model="inpTime"></label>
        </fieldset>
        <fieldset>
          <label for="aaqq"> Поисковоц адрес: <input type="url" id="aaqq" v-model="inpURL"></label>
        </fieldset>
        <fieldset>
          <label for="qqaa"> Неделя <input type="week" id="qqaa" v-model="inpWeek"></label>
        </fieldset>
        <fieldset>
          <input type="reset">
        </fieldset>
        <input type="submit" value="Отправить!" @click.prevent="disp">
      </form>
      <div id="inpdis" v-if="dispBool">
        <p>Инпут 1: {{inpInp}}</p>
        <p>Инпут 1.5: {{inpCheck}}</p>
        <p>Инпут 2: {{checkArray}}</p>
        <p>Инпут 3: {{inpHash}}</p>
        <p>Инпут 4: {{inpDate}}</p>
        <p>Инпут 4.5: {{inpDate2}}</p>
        <p>Инпут 5: {{inpMail}}</p>
        <p>Инпут 6: </p> <img :src="imagePreview" id="sixinput"/>
        <p>Инпут 7: {{inpMonth}}</p>
        <p>Инпут 8: {{inpNum}}</p>
        <p>Инпут 9: {{inpPass}}</p>
        <p>Инпут 10: {{inpRad}}</p>
        <p>Инпут 11: {{inpRang}}</p>
        <p>Инпут 12: {{inpSear}}</p>
        <p>Инпут 13: {{inpTel}}</p>
        <p>Инпут 14: {{inpTime}}</p>
        <p>Инпут 15: {{inpURL}}</p>
        <p>Инпут 16: {{inpWeek}}</p>
      </div>
    </div>
  </div>
</template>
<style scoped>
@keyframes menuanim {
  0% {
    opacity: 0;
    transform: translateX(-100px);
  }
  50% {
    opacity: 0.5;
    transform: translateX(-50px);
  }
  100% {
    opacity: 1;
    transform: translateX(0px);
  }
}

* {
  font-family: Arial;
}
#background {
  background-color: burlywood;
  width: 100vw;
}
h1 {
  text-align: center;
  font-family: "VHS";
  background-color: #cd9752;
  padding-top: 10px;
  padding-bottom: 10px;
  width: 100vw;
  border: black solid 1px;
}
#bogdan {
  width: 100vw;
  background-color: burlywood;
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  box-sizing: border-box;
  position: relative;
}
#sixinput {
  width: 25%;
  border: black solid 1px;
  background-color: burlywood;
  padding-top: 5px;
  padding-bottom: 5px;
}
#inpdis {
  transform-origin: 50% 0%;
  background-color: #cd9752;
  width: 30vw;
  font-family: Ebrima;
  animation: menuanim 0.6s linear 1;
}
#inpdis p{
  border: black solid 1px;
  background-color: burlywood;
  padding-top: 5px;
  padding-bottom: 5px;
}

</style>
